# C25. A rational Hesse plane chart and single sextic cube test

Use [cyclotomic.md](cyclotomic.md) and [crossratio.md](crossratio.md), with $F=\mathbf Q(\zeta),\ \lambda=\zeta-\zeta^2$. The bars and norms here refer to $F/\mathbf Q$. The variable names $u,v,w$ in this note are plane coordinates, not Picard labels. The $j=1$ and $j=-1$ surfaces in (80) of cyclotomic.md are isomorphic by swapping $X,Y$, which inverts $R$ and preserves $K$. On the admissible open the $j=1$ cube condition is equivalent in explicit rational plane coordinates to
$$
 \boxed{\quad 4(x^2-3xy+3y^2)((x-c)^2+3y^2)((x+c)^2+3y^2)
                                      \in\mathbf Q^{\times 3}.\quad}     \tag{83}
$$
The case $j=0$ has a related degree-twelve test in the same coordinates. These are arithmetic reductions, without any claim that (83) has only degenerate rational solutions.

## 1. The plane parametrization

Over $F$ put
$$
 \begin{aligned}
 P_j&=u^2v+\zeta^j v^2w+\zeta^{-j}w^2u,&
 Q_j&=u^2w+\zeta^j v^2u+\zeta^{-j}w^2v,\\
 U&=u^2-vw,&V&=v^2-wu,& W&=w^2-uv.
 \end{aligned}
$$
Write $G=(P_1,-\zeta^2 Q_2,P_2,-Q_1)=(X,Y,H,Z)$. A difference of cubes gives
$$
    X^3-H^3=P_1^3-P_2^3=\lambda^3 uvw UVW
                         = Q_2^3-Q_1^3 = Z^3-Y^3.
$$
For instance use $(a+\zeta b+\zeta^2 d)^3-(a+\zeta^2 b+\zeta d)^3=\lambda^3(a-b)(b-d)(d-a)$ with $a=u^2v,b=v^2w,d=w^2u$.

For $\mathcal F=(\zeta^{ij})_{0\le i,j\le2}$ and $\iota$ swapping the first two target coordinates one has
$$
 G(\mathcal F p)=-3\lambda\zeta\ \iota\overline G(p),
$$
where conjugation on the right acts only on the polynomial coefficients. This follows by expansion. For example $P_1(\mathcal F p)=3\lambda\zeta^2 Q_1(p)$ and $P_2(\mathcal F p)=-3\lambda\zeta P_1(p)$, and similarly $Q_2(\mathcal F p)=3\lambda\zeta^2P_2(p)$ and $Q_1(\mathcal F p)=-3\lambda\zeta Q_2(p)$. Consequently $G$ is equivariant for the target involution $\iota\circ\mathrm{bar}$ and the source involution $p\mapsto \mathcal F\bar p/\lambda$. The latter squares to one by $\mathcal F\overline{\mathcal F}=3I$. Its fixed vector space has rational coordinates
$$
        u=3y-x+(x-y)\lambda,\qquad
        v=-x+c-y\lambda,\qquad w=-x-c-y\lambda.                    \tag{84}
$$
Indeed substitution gives $\mathcal F\bar p=\lambda p$ and the three coefficients of $x,y,c$ are independent even over $F$. In this basis the involution is ordinary conjugation, so (84) with rational parameters includes all fixed projective points. For these representatives
$$
                 X=\zeta\bar Y,\qquad H=\zeta\bar H,\qquad
                       Z=\zeta\bar Z .
$$

Here is an explicit check that the plane map covers the required open. The base locus consists of the coordinate vertices and the three columns of $\mathcal F$. Indeed $P_1=P_2=0$ means $u^2v=v^2w=w^2u$, giving exactly these solutions, and all six annul $Q_1,Q_2$ as well. They are simple base points because the two independent initial linear terms at $(1,0,0)$ come from $P_1,Q_1$, and cyclic permutation and the Fourier relation handle the rest. No three are collinear by the nonzero entries and two by two minors of $\mathcal F$. No conic contains all six, since vanishing on the vertices leaves only the coefficients of $uv,vw,wu$, and evaluation on the three columns is invertible on these coefficients.

Blowing up the six points therefore gives a morphism to the smooth cubic $S$ with pullback hyperplane class $D=3L-\sum E_i$, where $L$ is the line class and $E_i$ the exceptional curves. Its square is three, giving two-dimensional image and degree one. There is no contracted curve. Indeed $D\cdot E_i=1$. The six conics through five of the points are irreducible, and their transforms have $D$-degree one. For every other plane curve of degree $d$ with multiplicities $m_i$, summing the six Bézout bounds gives $12d\ge 5\sum m_i$, hence $3d-\sum m_i>0$. Thus the proper birational morphism is finite and is an isomorphism by normality. The images of the three coordinate exceptional curves are the $L_{ab}$ of sum $-1$ and those over the Fourier columns are the $M_{ab}$ of sum one. For the first use $X=H,Y=\zeta^2 Z$ at the first exceptional and rotate, then use conjugation. In particular the open $K\ne0$ of interest avoids all six and is parametrized by the ordinary plane chart.

## 2. Exact equality of the cover tests

In the notation of cyclotomic.md put
$$
 g_L=\frac{(X-\zeta H)(Y-\zeta Z)}
            {(X-\zeta^2 H)(Y-\zeta^2 Z)(X^3-H^3)}.
$$
Substitution in the first four linear factors gives, respectively,
$$
 (1-\zeta)vU,\quad-\zeta(1-\zeta)uV,
 \qquad -(1-\zeta^2)uW,\quad-\zeta^2\lambda vW,
$$
so $g_L=\zeta^2/(\lambda^3 uvw W^3)$. With the rational normalization (84) the other factor of $R/K$ is its conjugate. Precisely
$$
 \boxed{\qquad
 \frac R K=Z^6 N(g_L)=\frac1{N(uvw)}
                         \left(\frac{N(Z)}{3N(W)}\right)^3,
 \qquad
 K=\frac{27 N(uvw)N(UVW)}{N(Z)^3}.
 \qquad}                                                          \tag{85}
$$
Here $Z^6=N(Z)^3$. Taking norms in (84) yields exactly (83). The branch curves over $F$ are the six lines given by the three coordinates and their Fourier transforms. For $j=0$ we instead obtain $R\in\mathbf Q^{\times3}$ precisely when $N(UVW)\in\mathbf Q^{\times3}$.

The exact program [hesse.py](hesse.py) and [log](hesse.txt) check the identities on 2,148 integer inputs and test (83) on primitive integer triples of height at most 120 up to the indicated signs. The only hits up to those signs are $(0,1,3),(1,1,0),(3,1,0)$, each outside the admissible open. This bounded test supplies no implication beyond its range.
