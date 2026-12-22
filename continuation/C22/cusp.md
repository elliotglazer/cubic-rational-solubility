# A constraint on the matching at a negative Gale place

Assume the *actual* marked graph and equal reduced norms of paper/aone.tex, with the local inputs of C29/toric-lifts.md §§1–3. In particular the place is split tame, $\alpha=0,\ \beta\ne0$ unramified, the normalized threefold action has zero first digit on the local group, and its inertia is either trivial or rank-one unipotent. Assume the Gale-coordinate hypotheses of C22/gale.md and C14/tritangent.md §3 with $a_i$ distinct, $v(q)=-3e<0$, and residue cardinality at least seven. The notation $q$ is exclusively the Gale parameter here. The normalized $a_i$ have one orbit of three distinct reductions outside the residue field, and the $b_j$ are integral.

There is a unique $d\in\mathbf F_3$ such that
$$
                  r_{d-i}=a_i\bmod\pi^{3e}\qquad (i=0,1,2).
$$
Indeed the roots of $A+q^{-1}B$ have these reductions by simplicity, each discrepancy has exact valuation $3e$, and Frobenius rotates $i,c$ oppositely. The power $3e$ also follows from unramified $\psi$ in the bracket hypothesis C14/tritangent.md (2) if only $v(q)<0$ is assumed. The exceptional factor appears with valuation multiplier $1,-2,1$ for $d=0,1,2$ respectively.

**Claim.** The inertia is nontrivial. For the reduced saturated inertia image $(z_e,z_f,z_g)$ in the equal-norm threefold coordinates one has
$$
 \boxed{\quad d=-z_f/z_g\ne0,\qquad
              d\,\beta(Q)-a(Q)=b(Q)z_e/z_g.\quad}                 \tag{1}
$$
Here $Q$ is arithmetic Frobenius, $a(Q)=(|\kappa|-1)/3\bmod3$, and the digit signs are those of C29/four.md. In the signed label frame of C23/triple.md §1 this gives $d=\operatorname{sgn}v(s)$ and $z_e/z_g=-\operatorname{sgn}v(u)$ when its identifications apply. The first assertion ties the cyclic matching of the two root triples to the actual marked Picard direction. It allows both signs in general.

## 1. Geometric variations of tritangent readings

Use the linear equations of C22/gale.md. Choose two points with all $X_i$ units, with $Y_0,Y_1,Y_2$ valuations respectively $(e,e,e)$ and $(e,e+1,e-1)$. For both, fix the leading units of $Y_0,Y_2$ and solve the trace equations by an integral linear section and a kernel parameter. These equations have independent reductions since $1,a_0$ are independent modulo $\pi$. Except at the second point when $e=1$, choose a nonzero residual kernel parameter so $X$ is nonzero modulo $\pi$. At the exception, take $Y_2=1$, so $X$ is automatically nonzero. In every case the reduced $X$ is independent of the unit of $Y_1$. The product equation therefore determines that unit by Hensel's lemma, with unit derivative.

At the exception we can moreover avoid vanishing of each
$$
 P_{i2c}=(a_i-r_c)X_i+(b_2-r_c)Y_2,\qquad i+c\ne d
$$
modulo $\pi$. Each of the six excludes at most one kernel parameter since the kernel direction has all three conjugates nonzero. These choices give points in open subsets, so we can require genericity for all unramified evaluations and distinct tangent directions. Write $\Delta$ for the change of valuation modulo three. Then
$$
 \Delta X_i=0,\qquad \Delta Y_j=j,\qquad
 \Delta P_{ijc}=j\,{\bf1}_{i+c=d}.                              \tag{2}
$$
Indeed outside the exception the ordinary $P$'s are units, and for $i+c=d$ one has $v(Y_j)<3e$.

For a plane $Y'_m$ formed from the three $\ell_{23}(b,c)$ with $b-c=m$, one also has
$$
                       \Delta Y'_m=m+d.                        \tag{3}
$$
To see this fix $j=m+d$, $i_0=d-c$. In the equations (1) of C22/gale.md for each of these lines, $Y_j$ vanishes modulo $\pi^{3e}$, and $X_{i_0\pm1}=-\gamma_\pm Y_{j\pm1}$ with $\gamma_\pm,1-\gamma_\pm$ units. The trace relation determines $X_{i_0}$ from the other two $Y$'s, the remaining linear equation being automatic. These are integral parametrizations with free $Y_{j+1},Y_{j-1}$, because the eliminated coefficient of $X_{i_0}$ is a unit. The reduced lines for different $i_0$ are distinct: setting $Y_{j+1}=1,Y_{j-1}=0$ gives an $X$-triple whose unique zero is at $i_0-1$. They therefore span the plane $Y_j=0$ modulo $\pi$, and their integral vectors span its reduction modulo $\pi^{3e}$ by a unit minor. A primitive equation of their common plane is proportional to $Y_j\bmod\pi^{3e}$ by a unit. This proves (3), without any distinctness assumption on the $b_j$. The reversed permutations give likewise $\Delta Y''_n=n-d$.

## 2. Transfer to the residual graph

Use the two-direction transfer of C19/absolute.md §3. For precision, that identity on the function field can be restricted to a dense open where its finite torsors, cochains and comparisons are defined. After subtracting an absolute primitive the differences are cohomology classes, and finite étale transfer specializes to the sum over the two directions after adjoining the directions. This last extension has degree a power of two for our two points, and multiplies valuations by a common nonzero factor modulo three. The common constant class cancels between points. Equivalently one can perform the calculation over this single extension from the start.

Each geometric tangent solution has **unramified actual scalar coefficient** relative to the good reference. In fact on graph inertia the reference has $I-1$ square zero and divisible by $\lambda$ on the graph lattice, by C29/toric-lifts.md: the monodromy on the threefold is divisible by $\lambda^3$ and passage to the graph loses at most two powers. A ramified twist would make $(I-1)/\lambda$ invertible on the graph for a tame generator, as the sum of a unit scalar and a square-zero operator. A Kummer with zero residual inertia then comes from a rational Tate vector already integral, hence is zero as a first cohomology class. Here we used the torsion interpretation of the tame local Kummer given in C29/toric-lifts.md §2. This contradicts the residual mark $(0,\beta,0)$, which has nonzero middle coordinate and is not a coboundary since $\alpha=0$. Neither nonvanishing nor unramifiedness of $\beta$ changes in these extensions.

It follows from basejoint:equation that on inertia the variation of the transferred solution has zero scalar coordinate, and its remaining coordinate belongs to the line
$$
              \langle z_f z+z_g u\rangle\subset M,               \tag{4}
$$
or is zero if there is no monodromy. In detail, the term $\phi\eta$ vanishes on inertia, any common reference twist cancels, and the second graph digit is a multiple of $-G(z_f,z_g)^t$ in the bottom plane by C29/toric-lifts.md (3). The two diagonal entries of $G$ agree modulo $\lambda$. A change of the initial model of $\eta$ by a coboundary is allowed by adding the coboundary of a lifted vector to each Kummer. For the transferred difference its possible extra inertia term is proportional to the scalar difference and vanishes. The $D$-action on inertia is trivial, so no choice of representative affects this assertion.

On the other hand the transfer has the same variation as the projection of the unit-torus Kummer by $p$ in C19/absolute.md §3. Since its scalar component is zero, to pair the variation with a root $x$ using intersection, it suffices to evaluate (2)–(3) on
$$
                        \sum_L (x\cdot L)[L]\pmod3.
$$
Indeed subtracting $x\cdot L_0$ from every coefficient just pairs with the scalar row. Over an unramified line field the inertia readings of these units are their valuations times one common nonzero normalization. Put $T_{abc}=P_{a+b,a-b,c}$. Here are tritangent decompositions modulo three for these rows, in the root notation of definitepair:model.
$$
\begin{array}{c|l|c}
 x&\text{tritangent expression}&\Delta\\ \hline
 z&-\sum_jY_j+\sum_{a,c}T_{a0c}&0\\
 h&-Y_2-Y_1+X_0+T_{000}-T_{001}-T_{002}+T_{010}-T_{011}
             +T_{020}-T_{022}-T_{100}-T_{200}+Y'_0 &d\\
 e_1&-Y_0+Y_2+X_0-X_1+\sum_c(T_{10c}-T_{20c})&1\\
 e_2&Y_0-Y_1-X_0+X_1+\sum_c(T_{02c}-T_{01c})&1\\
 e_3&T_{011}-T_{012}+T_{021}-T_{022}-T_{101}+T_{102}
                  -T_{201}+T_{202}&1
\end{array}
$$
For verification, the coefficients at $\ell_{j,j+1}(a,b)$ are respectively
${\bf1}_{j+1=1}-{\bf1}_{j=1},\ {\bf1}_{b=0}-{\bf1}_{a=0},\
b{\bf1}_{j+1=i}-a{\bf1}_{j=i}$, with cyclic indices. These are exactly the negatives of the trace pairings of definitepair:labels, hence the intersection pairings. Each expression has total degree zero modulo three and may be corrected by a multiple of three of a reference tritangent. The check in cusp.py verifies the coefficients and readings.

Thus up to an overall sign the transferred inertia is $u-dz$, since $(h,z)_d=1$ and the form on the $e_i$'s is minus the dot product. In particular it is nonzero. Comparison with (4) gives the first equality in (1). Isotropy of the nonzero rank-one image and equal reduced norms force every coordinate to be nonzero.

## 3. Frobenius and the other two grids

Write $q_0=1+\lambda^2a\bmod\lambda^3$ for the reference elliptic multiplier. On the toric image the normalized threefold Frobenius acts by $|\kappa|/q_0=1+\lambda^2a\bmod\lambda^3$, by C29/toric-lifts.md (1). Its normalized second row indexed by $g$ is $(-b,-\beta,0)$, by the graph convention C29/four.md §1. The eigenvalue equation gives the second equality in (1). Consequently if $b=0$ one needs $a\ne0,\ d=a/\beta$, whereas if $a,b\ne0$ one needs $d=-a/\beta$. If $a=0$ then $b\ne0$.

A cyclic change of the three line grids preserves $h,z,u$ on reduction and permutes the three $e_i$. Thus whenever the other grids also meet the negative-chart hypotheses, their matching indices are the **same** $d$. This conclusion does not rely on assigning them the same local frames. It follows by applying the same transfer calculation to each with its own pair of varying points. The argument gives a necessary condition and does not exclude either remaining matching globally. It does not show that a variable local Brauer evaluation can be absorbed in an unramified scalar choice.
