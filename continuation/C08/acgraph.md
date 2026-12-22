# The local lower test at a supplementary split sextic

Use the AC profile of C06/sextic.md. Set $F=\mathbf Q_3(\theta)$, $\theta^6=-3$, $j=\theta^3$, $\zeta=(-1+j)/2$, $\beta=(1+3j)/(1-3j)$ and $W=\zeta^\epsilon\beta^r$, $\epsilon=\pm1$, $r=0,1,2$. Take
$$
 b=-W^2,\qquad R=\frac{(-1+\theta^2)^3-1}{b-1},
 \qquad c=[\theta^3/(1-R)].
$$
Write $H=F^\times/F^{\times3}$, $L=U_5$ the image of the fifth unit group. Under the local identifications in AC,
$$
 W(c)=W(-c)=P_X=P_Y=I_X=I_Y=W(M_0)=W(T)=L,\qquad \dim L=4.
$$
Here $P$ is the pure first subspace of the branch, $I$ its second projection. In particular $W_B$ is a graph modulo $L$ in its first coordinate. The computation below obtains **rank three** for this graph $A:L\to H/L$ for every one of the six choices. It uses the mixed branch conventions from C27/local-branches.md.

As $U=0$ here, the torsion column $(U,c)$ shows $A(c)=0$. Thus the rank is maximal. By the cross pairing and this column, the first projection is $c^\perp$. In particular the ordinary test in equation (reverselower:test) has local condition
$$
                     W_{\mathcal D}=c^\perp\times L
$$
of dimension $7+4=11$ since the second projection and the omitted space are both $L$. Its opposite has dimension five. Thus each such completion contributes an **increase of three** to the Euler difference relative to the branch condition, even though both scalar projections $P,I$ have the desired dimensions. This obstructs using AC directly to keep the number of lower tests bounded as the auxiliary field degree increases. This is a statement about the local index, without any assertion about independence of particular global restrictions.

## Computation

Choose $C$ representing $c$ with $v(C-1)=5$ by removing cubes. Set $\alpha^3=C$, $D=F(\alpha)$. Use the small roots
$$
 X_\pm(1-X_\pm)=C^{\pm1}z_\pm^3,\qquad P_\pm=(X_\pm-1,\alpha^{\pm1}z_\pm).
$$
Choose $z_+$ successively equal to $\theta,\theta^2,\theta^2+\theta^3$, with $z_-$ differing by a linear combination of $\theta^2,\theta^3,\theta^4$ with balanced digits ensuring $[1-X_-]=[1-X_+]=y$. The three $y$ have depths $7,8,8$, and subtracting the second from the third gives depth nine. They complement $c$ in $L$. The logged negative coordinates below represent $-A(y)$.

Let $A_i$ be the plus points with $z_+=\theta^i$, $1\le i\le3$, and $x_i$ their small roots. For each $y$ first find $e_i$ giving
$$
 [f_R(P_+)f_R(P_-)]=\sum e_i [1-x_i]\quad\text{on }D,
 \qquad f_R(X-1,Z)=\frac{1+\zeta^2X-jZ}{X}.
$$
This function is the tangent ratio of C27/local-branches.md simplified in these coordinates. Correct $P_+$ by $-\lambda\sum e_iA_i$. This kills the sum of the middle characters on $D$. Put $Y=1-X_+$, $Q^3=Y$, $M'=F(Q)$, and set $q_+=Q$, $q_-=Q\sqrt[3]{(1-X_-)/Y}\,\zeta^k$. The displayed radical of the ratio is taken in $F$. The script finds $k$ for which
$$
 [a(q_+)a(q_-)]=\sum e_i [1-x_i]\quad\text{on } M',
 \qquad a(q)=\frac{q-\zeta}{\zeta q-1}.
$$
The inverse formula in C27/local-branches.md gives zero middle over $M'$ too, hence over $F$, since the restriction kernels $\langle c\rangle$ and $\langle y\rangle$ are disjoint. Over $N=M'(\alpha)$ both characters vanish. The first residual is then
$$
 \left[\frac{j(q_+-\alpha z_+)}{q_+(q_+-1)}\right]
 -\left[\frac{j(q_--\alpha^{-1} z_-)}{q_-(q_--1)}\right]
 -\sum e_i[f_R(A_i)].
$$
The kernel of restriction to $N$ is contained in $L$, so the answer modulo $L$ is well-defined.

Eliminate in $N$ using the classes of $\theta$ and $1+\theta^a$ for $a=1,2,4,7,8,9$ in this order. They span the restriction from $F$ since $c$ has depth five. The six pivots are $28,37,46,64,80,81$ for depth seven and $26,35,44,62,77,81$ for depth eight. Below are the first three coordinates of the **negative** residual in this basis. These three entries are unaffected by the relation in the last three generators.

| $\epsilon$ | $y_7$ | $y_8$ | $y'_8$ |
| --- | --- | --- | --- |
| $1$ | $(2,2,1+r)$ | $(0,2,1)$ | $(0,2,2)$ |
| $-1$ | $(1,2,1+r)$ | $(0,1,2)$ | $(0,1,1)$ |

Each matrix is invertible over $\mathbf F_3$. The three coordinates survive reduction modulo $L$, proving the asserted rank.

## Reproduction

Run python3 acgraph.py in this directory. The full choices and seven-coordinate eliminations are in acgraph.txt. The arithmetic uses mw6.py, C06/neutral.py and C27/seventh.py and extensions.py. The base ring is computed modulo $3^{21}$, i.e. through precision 126 in $F$. Unit comparisons need only depths $9,27,81$ in $F$, either cubic, and $N$ respectively, by cubing principal units as in C27/local-branches.md. Small roots are checked beyond depth 60 and the extracted base cube root beyond depth 70. The denominators in the final tangent formulas have valuations below 100 in $N$. The decoded residual lies in the six-dimensional image in all 18 trials, which also checks descent after the two middle corrections.
