# A bound on the number of distinct section twists

Consider a quadratic ordering field $K/k$, and $F=K(\zeta_3)$. Suppose the involution of $K/k$ extends to an involution $\tau$ of $F$ fixing $\zeta_3$. Let $b\in K^\times$ with $b/\bar b$ a noncube. For $T\in k(t)^\times$ suppose that its cube class has $n>0$ geometric branch points and that every such point has residue degree prime to three over $F$. In particular this holds for products of $K$-linear forms, including infinity if it is branched.

**Bound.** Suppose the elliptic curves
$$
                    E_{b_j T}:\qquad y(y+b_j T)=x^3
$$
have nontorsion sections over $F(t)$ for $r$ constants $b_j\in F^\times$ of pairwise distinct cube classes, including $b_1=b,\ b_2=\bar b$. Then
$$
                                  r\le n-4.                      \tag{1}
$$
Consequently no family with at most six such geometric branches can have both a nontorsion section on the exchanged pair and one on a distinguished twist $E_{cT}$ with $c\in k^\times$. The classes of $c,b,\bar b$ are pairwise distinct by conjugation. This applies also to the anti-invariant distinguished point. No hypothesis on a prime-value theorem, on finiteness of Tate–Shafarevich groups, or on the particular elliptic ranks of specializations is needed.

The result concerns sections, and does not exclude isolated rank jumps. [C26/sections.md](../C26/sections.md) treats a single conjugate pair by a separate argument, including more branches in that case.

## 1. Primitive labels

Let $C$ be the smooth projective curve $w^3=T(t)$. The genus is $n-2$, by Riemann–Hurwitz. Write $\epsilon_i=\pm1$ for the orders of $T$ at the geometric branches modulo three. Thus $\sum\epsilon_i=0$ in $\mathbf F_3$. A section at $a=b_j$ gives a nonconstant map
$$
                    f_a:C\longrightarrow E_a,\qquad
                 (t,w)\longmapsto (x/w^2,y/w^3).
$$
It intertwines the deck action $w\mapsto\zeta_3 w$ with $(x',y')\mapsto(\zeta_3 x',y')$. A constant image would be one of the three fixed points, giving only first torsion. Define the labels
$$
                       h_{a,i}=\operatorname{ord}_i(y)/\epsilon_i
                               \quad\bmod3.
$$
As in [arrangements.md](arrangements.md) §1, the divisor of $y$ is divisible by three away from these points, and $y/(aT)^{h_{a,i}}$ has cube unit residue at each branch after removing a cube power of the parameter. These assertions follow by putting $s=y/(aT)$ in $x^3=(aT)^2s(s+1)$, when the respective reductions of $s$ are $0,-1,\infty$. The labels are then $2,1,0$.

We may take the labels of every map nonconstant. If a label vector is constant $h$, then $y/(aT)^h$ is a constant times a cube over $F(t)$. The constant is a cube since its restriction to a residue extension of degree prime to three is a cube. Tangent descent by $y$ on this curve, after subtracting a first-kernel point, now divides the section by $1-\zeta_3$ over $F(t)$. Indeed the divisor of $y$ is three times the difference of $(0,0)$ and infinity and the first torsion readings span $[aT]$. This cannot continue indefinitely since the corresponding degree on $C$ divides by three at each step. For $b,\bar b$ use conjugate choices.

Let
$$
 \begin{split}
   V&=\{h\in\mathbf F_3^n:\ \sum_i\epsilon_i h_i=0\}/\langle\mathbf 1\rangle,\\
   (h,h')&=\sum_i\epsilon_i h_i h'_i .
 \end{split}                                                       \tag{2}
$$
This space is nonsingular of dimension $n-2$ and every label vector gives a class there.

## 2. Orthogonality and independence

For different constants $a,a'$ among the prescribed classes,
$$
                        (h_a,h_{a'})=0.                          \tag{3}
$$
To see it move infinity off the branches and write the classes of $T,y_a$ as $T_0\prod_i(t-\theta_i)^{\epsilon_i}$, $Y_a\prod_i(t-\theta_i)^{\epsilon_i h_{a,i}}$, where $T_0,Y_a\in F^\times$. Each expression is defined over $F$, taking the exponents constant on every orbit. The angular residue identities are
$$
 Y_a(aT_0)^{-h_{a,i}}
 \prod_{j\ne i}(\theta_i-\theta_j)^{\epsilon_j(h_{a,j}-h_{a,i})}=1
                    \quad\bmod F(\theta_i)^{\times3}.
$$
Raise to $\epsilon_i h_{a',i}$, divide by the expression with $a,a'$ exchanged and multiply over all branches. This is a product of norms over residue fields, so is a cube in $F$ itself. The constant $Y$-factors vanish by (2), and differences cancel in pairs since $-1$ is a cube. The surviving class is $(a'/a)^{(h_a,h_{a'})}$, proving (3).

In fact all the classes $h_a$ are independent in $V$. Suppose $\sum_a m_a h_{a,i}=u$ is a constant relation. Then $\prod y_a^{m_a}/T^u$ is a constant times a cube, and the constant has class $\prod a^{m_a h_{a,i}}$ at each branch. These identities hold in $F^\times/F^{\times3}$ by the residue-degree assumption. Take a nonzero relation of minimal support. For any linear functional $\ell$ on the span of the constant classes this yields another relation with coefficients $m_a\ell([a])$. Subtracting any scalar multiple of the first relation is also allowed. If two indices with nonzero coefficient occur, choose the functional to distinguish them, and subtract the multiple eliminating one. This contradicts minimal support. A single-index relation contradicts nonconstancy.

Suppose now that $r\ge n-3$. The span of these classes has codimension at most one in $V$. If $h_b$ were isotropic then $h_{\bar b}$ would also be isotropic by conjugation. Both would lie in the orthogonal complement of the span by (3), contradicting independence. It follows that
$$
                     3\nmid\deg f_b,\qquad 3\nmid\deg f_{\bar b}.
                                                                      \tag{4}
$$
In detail, the branch point labelled $2,1,0$ maps to the fixed point $(0,0),(0,-b),O$, respectively. Its local degree is $\epsilon_i\bmod3$ since the deck action has tangent multiplier $\zeta_3^{\epsilon_i}$ there and the multiplier at the target is $\zeta_3$. The other preimages of each fixed point come in triples. Therefore each weighted count $\sum_{h_{b,i}=j}\epsilon_i$ equals $\deg f_b\bmod3$. This gives $(h_b,h_b)=2\deg f_b\bmod3$, proving (4).

## 3. Integral projectors away from three

Here is a useful fact that does not require any branch rationality. Write $A=\operatorname{Jac} C$, and consider the rational symmetric projectors
$$
                    e_a=\frac{f_a^* f_{a,*}}{\deg f_a}
                              \quad\in\operatorname{End}_F(A)\otimes\mathbf Q.
$$
They commute with the deck action. For distinct $a,a'$ above, $\operatorname{Hom}_F(E_a,E_{a'})=0$. In fact after adjoining cube roots the identifications with $E_1$ have ratios given by the cubic twisting characters. All geometric endomorphisms of $E_1$ are defined over $F$ and commute with the scalar action. Distinct characters therefore rule out every nonzero homomorphism. Consequently the projectors are mutually orthogonal with elliptic images, and their complementary summand has dimension $n-2-r\le1$.

Put $\mathcal O=\mathbf Z[\zeta_3]$, acting via the deck transformation, which satisfies $1+\zeta_3+\zeta_3^2=0$ on $A$ by the genus-zero quotient. For each prime $\mathfrak l$ of $\mathcal O$ away from three, let $T_{\mathfrak l} A$ denote the corresponding component of the ordinary Tate lattice. Each image line of $e_a$ in its rationalization is a one-dimensional representation over $\operatorname{Frac}(\mathcal O_{\mathfrak l})$, of character $\rho_a$. Indeed $T_\ell E_a$ has rank one over $\mathcal O\otimes\mathbf Z_\ell$ and the image embedding is equivariant. The ratios of the characters are the corresponding cubic characters up to a common choice of orientation. In particular their reductions at $\mathfrak l$ are pairwise distinct, since $\zeta_3-1$ is a unit. The remaining summand, if present, has one character $\rho_*$ on this same component. For example this also follows by rank subtraction since the lattice of the whole Jacobian has $\mathcal O$-rank $n-2$, as seen in complex homology.

If $\bar\rho_b$ is distinct from all remaining residual characters on that component, then $e_b$ is integral on $T_{\mathfrak l} A$. Here the bar on $\rho$ denotes reduction. For each other line $j$ choose $g_j\in G_F$ distinguishing the two characters after reduction. Then the product of the integral operators
$$
           \frac{\rho_A(g_j)-\rho_j(g_j) I}
                    {\rho_b(g_j)-\rho_j(g_j)}
$$
is the projector $e_b$, by its action on each rational line. Thus failure of integrality requires $\bar\rho_b=\bar\rho_*$. But conjugation by a lift of $\tau$ carries $e_b$ to $e_{\bar b}$, and preserves the integral lattice on the **same** $\mathfrak l$-component because $\tau$ fixes $\zeta_3$. It would follow that $e_{\bar b}$ also fails to be integral there, so $\bar\rho_{\bar b}=\bar\rho_*$. This contradicts the distinctness of the two cubic twists. This proves integrality at every prime away from three. No stability assertion for the remaining line under $\tau$ is needed.

## 4. Contradiction

The projector $e_b$ is integral also at three by (4). Hence it is an actual endomorphism of $A$. Indeed for a positive integer $N$ clearing its denominator the endomorphism $Ne_b$ kills $A[N]$ by integrality on all Tate lattices and therefore factors through multiplication by $N$. A nonzero proper symmetric integral projector splits a principally polarized abelian variety as a product with the product polarization. This is impossible for a smooth connected curve's Jacobian. Concretely the elliptic projection in such a product, composed with the Abel map of $C$ over an algebraic closure, would induce that projection on Jacobians. Its composition with its adjoint is the identity. By the degree formula for curves this would be a map of degree one from $C$ to the elliptic curve, although $\dim A\ge r\ge2$. This proves (1).

For a scalar on a higher-dimensional projective space with geometric linear branches, the same obstruction follows by restricting to a generic projective line when the branch field degrees satisfy the stated assumption. Work over a purely transcendental extension of the constants, taking the line parameters fixed by $\tau$. Branches remain distinct, the sections remain nonconstant on the covering curve and the indicated constant cube classes stay distinct. The lattice argument applies after choosing an embedding of the resulting finitely generated field into $\mathbf C$.
