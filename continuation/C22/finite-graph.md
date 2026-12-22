# The rank-one finite obstruction survives the graph maps

This strengthens the finite counterexample in C24/mixed-odd.md §4. A possible shortcut would be to use the full graph isogeny $f=\psi$, $g=3\psi^{-1}$ of scalarassembly.tex, instead of the threefold finite groups alone. In the model below these maps are adjoint and have both composites equal to three, respect $\lambda$, kill the particular matched two-layer classes under $g$, and give the expected plane restrictions on first images of $f$. The marked class nevertheless survives on the fivefold. This is a counterexample only to formal consequences of the listed finite data, with no assertion of arithmetic realizability.

## 1. Groups

Let $Y=P\oplus E^2$ denote the product. The two grade labels $A,B$ for $Y$ refer to the **threefold** grades. Thus the scalar additive finite group belongs to $Y_B$. Use determinant pairings on the indicated mutually orthogonal planes, divided by their orders per coordinate, with the signs specified below. Take
$$
\begin{array}{c|c|c}
 &\text{coordinates and orders}&\text{pairing signs}\\\hline
 Y_A&(a,b)_9&+\\
 Y_B&(a,b)_9,\ (p,q)_3,\ (u,v)_3,\ (x,z)_3 &-,+,-,-\\
 J_A&(a,b)_3,\ (c,d)_3&+,+\\
 J_B&(a,b)_9,\ (c,d)_3,\ (e,l)_3&+,+,+ .
\end{array}
$$
The $p,q$ plane is the threefold primary pair $H,G_\gamma$. The last two planes on $Y_B$ are the two scalar additive first groups, with $u,v$ the $f$-axis $\beta,\gamma$ and $x,z$ the **negatives** of the $g$-axis $\beta,\gamma$. The opposite scalar finite groups are zero. We both denote a coordinate and its unit vector by the same letter when unambiguous.

Use the following maps from each row to its opposite grade:
$$
\begin{array}{c|l}
 Y_A&\lambda(a,b)=(a,-3b,0,0,0,0,0,0)\\
 Y_B&\lambda(a,b,p,q,u,v,x,z)=(-3a,b)\\
 J_A&\lambda(a,b,c,d)=(3a,3b,0,-d,0,0)\\
 J_B&\lambda(a,b,c,d,e,l)=(-a,-b,c,0).
\end{array}
$$
Then $\lambda^2=-3$, and $\lambda$ between grades is minus its opposite adjoint. Define the two graph maps by
$$
\begin{array}{c|l}
 J_A&f(a,b,c,d)=(3a,3b)\\
 J_B&f(a,b,c,d,e,l)=(a,-3b,a,e,c,0,-a,-e)\\
 Y_A&g(a,b)=(a,b,0,0)\\
 Y_B&g(a,b,p,q,u,v,x,z)=(3a,-b+3(q+z),0,-v,0,-p-x).
\end{array}
$$
The formulas are reduced modulo the orders of the target coordinates. Substitution gives
$$
                 f^\dagger=g,\qquad fg=gf=3,\qquad
                 f\lambda=\lambda f,\quad g\lambda=\lambda g.
$$
For instance on $J_B$ the second coordinate of $gf$ is $3b+3(e-e)$ and its last is $-a+a$, while $fg$ on $Y_B$ has first two entries $3a,3b-9(q+z)$, and all its others are zero. On the two large planes the signs on $Y_A,Y_B$ are opposite. That sign is needed for the given $\lambda$-adjunction. A generator check for all the displayed maps and all pairings is in [finite-graph.py](finite-graph.py).

## 2. The marked and correcting classes

The $P$-parts of the first kernels on $Y_A,Y_B$ have dimensions one and three. Their radicals are $v_0=(0,3)$ in grade $A$ and $G_\alpha=(3,0)$ in grade $B$, omitting the last six coordinates. On the $P$-part of $Y_B$ take
$$
                 P_3=(-1,0),\qquad V_2=(0,3)+q .
$$
Then $\lambda^2P_3=G_\alpha,\ \lambda V_2=v_0$, and
$$
 g(\lambda P_3)=g(V_2)=0,\qquad g(u)=0,\quad
               g(p)=g(x),\quad g(q)=g(z).
$$
The first two vanishings reflect equality of the two planes through the two layers with genuine scalar images. The third is the free bottom $f\beta$ correction. The last two express the agreement up to sign with the scalar $g$-planes, using $k=1$ and the preceding vanishings. The images of first kernels on the fivefold side are
$$
 f(J_A[\lambda])=0,\qquad
 f(J_B[\lambda])=\langle G_\alpha,q-z\rangle .
$$
In particular the latter projection uses only the marked and the common pure $g\gamma$ directions. There is no first image on the $H$-line with its nonzero middle.

One has $\langle V_2,p\rangle=-1/3\bmod\mathbf Z$ and $\langle V_2,q\rangle=0$. The actual $P_3$ has zero pairing with $p,q,G_\alpha$, already after the proposed mixed correction. Yet
$$
                  \eta=-g(P_3)=3a\ne0\ \text{in }J_B,\qquad
                      f\eta=G_\alpha .
$$
In particular this system admits the projected mark equation and the two vanishing fourth tests but does not force $\eta=0$.

A concrete failure of a possible additional lifting argument is worth recording. The adjusted $V_2^0=V_2-q=(0,3)$ lies in $3Y_B$. If $3U=V_2^0$ then $3g(U)=g(V_2^0)=-g(q)\ne0$. Thus applying $g$ to a longer threefold lift does not give a two-layer class with zero scalar image. The latter class would be subject to the two-layer plane matching. This failed shortcut would have used the nonzero pairing of $V_2$ with $H$ to rule out a long alternating block.

## 3. Scope and next test

The model tests the finite adjunctions, matching equalities and first projections above. It does not incorporate every possible fivefold local condition or compute the first Selmer group of the fivefold. In particular it has five and one first finite dimensions on $J_B,J_A$, respectively. A separately proved upper bound on the relevant first dimensions, or an additional compact comparison, could still impose a constraint missing here. Running Python 3 on finite-graph.py verifies the maps on generators, counts the first images by direct enumeration, and checks the marked and correcting classes above. It gives first image orders $1,9$ on the $J$-side.
