# From the marked CM lattice to a point on the cyclic cubic surface

Proof draft, 22 December 2026. This is a **sufficiency** argument for the simultaneous elliptic and lattice conclusion of trace-elliptic §§1–5 and cyclic-hesse §3. It bypasses the issue in trace-elliptic §6. It neither asserts that the arithmetic arguments there have been fully audited nor supplies the still-needed generalizations of those arguments for every line group.

## 1. The sufficient input and the auxiliary threefold

Let $X:G(x)+bT^3=0$ be smooth over a number field $k$ with $x$ three coordinates. Choose a $k$-line in the base plane with full-rank linear parametrization $x=x_0(Y,Z)$. Put $g(Y,Z)=G(x_0(Y,Z))$, assumed separable. Define
$$
 C_t:t g(Y,Z)+b T^3=0,\qquad
 W_t:G(x)=t g(Y,Z).
$$
The threefold is smooth by the smoothness of the ternary and binary forms. Write $S_t$ for its Fano surface, $J_t=\operatorname{Alb}(S_t)$ and $\mathscr P_t=\operatorname{Alb}^1(S_t)$. In particular $W_1$ has the rational graph line $L_0:x=x_0(Y,Z)$.

If $C_t(k)$ and $\mathscr P_t(k)$ are both nonempty, then $X(k)$ is nonempty. Indeed a point with $T=0$ is already a point on the branch cubic of $X$. Otherwise scale to $T=1$, so $t g(y,z)=-b$. In the hyperplane $(Y,Z)=(yT,zT)$ the threefold is precisely $X$. Use the rational point to translate the Albanese torsor to its abelian variety, pull the difference theta divisor back to $S_t$ and take its self-intersection. The minimal cohomology class $\Theta^3/3!$ gives degree $\Theta^5/3!=20$. Some closed point on the Fano surface therefore has degree prime to three. Intersecting its line with this hyperplane (or taking a point on it in case of containment) and applying the [Alexeev–Schreieder theorem](https://arxiv.org/abs/2609.15930) finishes. All this also works after a ground field extension of degree prime to three.

On $W_1$ use $\sigma:x\mapsto\zeta x$ with the binary coordinates unchanged. On $C_1$ use $\rho:T\mapsto\zeta T$. Use the same letters on the Albanese torsors and Jacobians. The twists to $W_t,C_t$ are **identical** in the sense that the identifications with $W_1,C_1$ over $\sqrt[3]t$ scale $x$ and $T$ respectively by $t^{-1/3}$. On geometric points the new actions are
$$
                \sigma^{c_t(s)}s,\qquad \rho^{c_t(s)}s,
          \qquad \zeta^{c_t(s)}=s(\sqrt[3]t)/\sqrt[3]t .
$$
Put $E=\operatorname{Jac}(C_1)$, $\lambda=\rho-\rho^2$, and use the corresponding operator for $\sigma$ on its nontrivial factor. Write $\chi$ for the cyclotomic sign.

Use the Hesse coordinates of cyclic-hesse §1, with the constant $b$ absorbed by the same fixed coordinate changes throughout the geometric computation. Its surface lines $L_{i\ell v}$ are indexed by $i,\ell,v\in\mathbf F_3$. Their projections are the nine flex tangents $\ell_{i\ell}$ of $G=0$, with corresponding flexes $Q_{i\ell}$. On each tangent there is a linear form $h_{i\ell}$, chosen by the equation $T=h_{i\ell}(x)$ of $L_{i\ell0}$. Thus
$$
            G|_{\ell_{i\ell}}=-b h_{i\ell}^3,\qquad
            L_{i\ell v}:\ T=\zeta^{-v}h_{i\ell}(x).
$$
For a fixed $i$, the forms come by restriction from the same ambient linear form, a fixed multiple of the $i$th axis coordinate.

## 2. The two sets of maps

For each $Q=Q_{i\ell}$ the hyperplane of $W_1$ with $x$ on the corresponding tangent cuts out the cone
$$
                    g(Y,Z)+b h_{i\ell}(x)^3=0
$$
with vertex $Q$. Its lines through the vertex give a family indexed by $C_1$, by fixing $[Y:Z:h_{i\ell}(x)]$. Denote the induced map of Albanese varieties by $j_{i\ell}:E\to J_1$. In the reverse direction intersect a general line of $W_1$ with this hyperplane and read $[Y:Z:h_{i\ell}(x)]$. This is a rational map from the Fano surface to $C_1$, regular at lines not in the hyperplane and not through its vertex. Subtract a binary flex $O$ to obtain $r_{i\ell}:S_1\rightarrow E$. A rational map to an abelian variety extends on a smooth source. Use the same letter on the Albanese torsor after choosing origins, and for its linear part $J_1\rightarrow E$ where indicated. The maps intertwine $\sigma$ with $\rho$ since $O$ is fixed. In particular the $j_{i\ell}$ land in
$$
                         B=(\sigma-1)J_1 .
$$

The relations of cyclic-hesse §2 hold here as identities of maps, including their constants on the torsor. For a general line written as a graph $x=x_1(Y,Z)$, the linear section $X\cap\{x\in\operatorname{im}x_1\}$ identifies with $C_1$ since $G(x_1)=g$. The $r_{i\ell}$ are exactly the intersections with $L_{i\ell0}$ minus $O$. The graph condition is open and nonempty by $L_0$. The further finitely many incidence conditions can be avoided on a dense open: lines meeting any fixed vertex form only a curve and the lines in a fixed cone hyperplane likewise. In particular $r_{i\ell}(L_0)=f_{i\ell}$ in the marked notation for the chosen line.

Write
$$
          \mathcal D_i=r_{i1}-\rho r_{i0},\qquad
          R_i=\mathcal D_i/\lambda
$$
on the linear parts, using rational homomorphisms for the latter. Put $R=(R_i)$. The tritangent identities give
$$
        \mathcal D_i-\mathcal D_{i-1}=-\lambda r_{i0},\qquad
                        \sum_\ell r_{i\ell}=0 .                       \tag{1}
$$
The division by $\lambda$ here is in $\operatorname{Hom}\otimes\mathbf Q$, not division of a point.

We compute on the indicated cone families. For the same $i$ and distinct $\ell,\ell'$,
$$
                       r_{i\ell'}j_{i\ell}=1
$$
on the linear parts: restricting the common coordinate form to the intersection of the two tangents gives exactly the parameter $T$ of the cone line. The intersection is not its vertex since a flex tangent meets the branch cubic only at its own flex. Thus $r_{i\ell}j_{i\ell}=-2$ by (1). Also
$$
                       r_{i+1,0}j_{i\ell}=\rho^\ell .
$$
Indeed $L_{i,\ell,0}$ meets $L_{i+1,0,\ell}$ by the explicit tritangent with indices $(\ell,0)$ of cyclic-hesse §2. At the intersection of their two projected tangents the second linear form equals $\zeta^\ell$ times the first one. Evaluating on the cone line gives the formula. This computation uses the open definition of $r$ away from its own cone, so there is no issue with extending a map along its own indeterminacy.

These formulas and (1) imply
$$
               Rj_{i\ell}=\rho^\ell e_i-\rho^{-\ell} e_{i-1}.           \tag{2}
$$
For instance the $i$th numerator is $1+2\rho,-2-\rho,1-\rho$ respectively for $\ell=0,1,2$, giving $\lambda\rho^\ell$; the two adjacent coordinates then follow by subtraction. The nine vectors (2) generate exactly
$$
   N=\{x\in\mathbf Z[\rho]^3:\ \textstyle\sum x_i=0\bmod\lambda\}.
$$
They include all differences and generate $\lambda e_i$ by subtracting a multiple of the $\ell=0$ vector from the $\ell=1$ vector.

Here $\dim B=3$. Indeed the usual residue description of $H^{2,1}(W_1)$ has linear numerators times the volume form divided by the square of the cubic. The chosen lift of $\sigma$ has determinant one and fixes the defining form. Thus the two binary numerators are invariant and the three ternary numerators have a primitive eigenvalue. This gives the dimensions by the intermediate Jacobian description. Alternatively, (2) gives dimension at least three. The three plane-joining families indexed by the branch cubic, joining its point to one of the three binary roots, give a fixed abelian surface: each has restricted theta degree two by the same incidence argument as below, their sum as homomorphisms is zero by a plane section, and the three maps are permuted by all permutations of the three roots acting via binary linear changes preserving $g$. The Gram matrix therefore has diagonal two and off-diagonal minus one by symmetry, proving dimension at least two for the fixed part.

## 3. Identifying the integral lattice

The restriction $R|_B$ is a rational isomorphism by (2). Consequently any relation among the vectors (2) also holds among the $j_{i\ell}$, since rational and integral homomorphisms both inject into rational homomorphisms. Regard the free Eisenstein lattice $N$ as a product of three copies of $E$ in any Eisenstein basis; inclusion induces a degree-three map $i:N\to E^3$. The relations give an actual isogeny $j:N\to B$, with
$$
                   Rj=i\ \text{rationally},\qquad
                   \mathcal D j=\lambda i\ \text{integrally}.           \tag{3}
$$

In fact $j$ is an isomorphism. The principal theta polarization on $J_1$ restricts to degree two on each $j_{i\ell}$. To see this use the restriction of theta to the Fano surface, numerically twice an incidence divisor ([Roulleau, p. 316](https://www.i2m.univ-amu.fr/perso/xavier.roulleau/Site_Pro_English/Publications_files/Fano%20Surfaces%20with%2012%20or%2030%20Elliptic%20Curves.pdf#page=4)). A general line meets the cone hyperplane in one point away from its vertex, hence meets precisely one of its ruling lines, with multiplicity one. Scheme-theoretically on this open chart this incidence condition on the ruling parameter is equality to the image of the intersection point under projection from the vertex. Thus the incidence degree on the parameter curve is one.

In the rational coordinates (2) the Hermitian metric is the identity. Indeed the three phase choices of each consecutive pair have equal squared norm two, forcing its off-diagonal entry to vanish. The three sums of adjacent diagonal entries equal two, forcing each diagonal to be one. Thus the polarization pulled back to $N$ is exactly the pullback of the product polarization by $i$, of degree nine. If $j$ had degree greater than one it would have degree three and $B$ would be principally polarized by restriction. A proper principally polarized subvariety splits off as a polarized direct factor by using its polarized adjoint as a retraction. This contradicts irreducibility of the theta divisor, the image of the difference morphism of the Fano surface ([Clemens–Griffiths, Theorem 13.4](https://mathweb.ucsd.edu/~eizadi/207A-2016/ClemensGriffiths.pdf#page=70)). This proves the isomorphism including at three.

For descent, the same formula (3) of cyclic-hesse holds for $\mathcal D$ as for its value $D$ at $L_0$ because it was derived from the indices of the lines and the tritangent relations. Explicitly if $s$ sends $i$ to $p(i)$ with permutation sign $a$ and rotates the linear forms by $d_i$, then for every general line $M$
$$
 s\mathcal D_i(M)=\chi(s)a\,\rho^{d_i+d_{i+1}-d_{i+2}}\,
               \mathcal D_{p(i)+(a-1)/2}(sM).
$$
The origin contributions cancel since $sO-O$ is fixed by $\rho$. In the diagonal notation include the $-d_*$ term as in trace-elliptic.

Use exactly the form $\mathcal T$ of $E^3$ in cyclic-hesse §2: the indicated permutation, the sign $a$, and the inverse rotations but no extra $\chi$. Then $\mathcal D$ takes the marked torsor to $\mathcal T^\chi$, and its linear part divided by $\lambda$ takes $J_1$ rationally to $\mathcal T$. Hence the isomorphism $j:N\to B$ descends for that form of $N$, by (3) or by uniqueness of its rational inverse. It is deck-equivariant. The index-three inclusion is now denoted by $i:N\to\mathcal T$.

## 4. The actual marked class

Write $p$ for the point of $\mathscr P_1(k)$ given by $L_0$ and
$$
                          \delta=\sigma p-p.
$$
Then $\delta\in B$. Indeed a geometric line joining any point of the ternary branch cubic to a binary root is fixed by $\sigma$. Subtract its Albanese point from $p$ before applying $\sigma-1$. Thus the affine translate $p+B$ is stable by $\sigma$ and by Galois, hence twists to a torsor inside $\mathscr P_t$.

On $B$ put $u=(\sigma-1)/\lambda=-\sigma^2$, a unit. Identify $B$ with $N$ as above. Then
$$
                       \delta^\sharp=u^{-1}\delta\in N^\chi(k).
$$
For the assertion about the sign, $s\delta=\sigma^{\chi(s)}p-p$ for every $s$, and on differences
$\sigma^j p-p=(1+\cdots+\sigma^{j-1})\delta$ for $j=1,2$. This gives $s\delta=\chi(s)s(u)u^{-1}\delta$.

Let $D=(D_i)=\mathcal D(p)$. By evaluation at $p$ and $\sigma p$, then (3),
$$
       \lambda i(\delta)=\mathcal D(\sigma p)-\mathcal D(p)
                         =(\rho-1)D .
$$
Therefore $i^\chi(\delta^\sharp)-D$ is a rational point of $\mathcal T^\chi[\lambda]$. It vanishes under the independent binary-sign hypothesis of the arithmetic construction. Indeed the three binary flexes form the fixed-point torsor of the order-three action. The differences give $E[\lambda]$ with character the sign $\epsilon$ of their permutation: an affine permutation of three letters acts on differences through its sign. An element acting negatively there and trivially on $\chi$ and the frame acts by $-1$ also on $\mathcal T^\chi[\lambda]$. The same argument on $(\ker i)^\chi$, a line in $N^\chi[\lambda]$, gives uniqueness of the rational lift. It suffices here to take the independent binary sign on the kernel of the entire line and cyclotomic data; the scalar CM action on $\mathcal T$ descends to $N$ via the common $E$ factor. Hence
$$
                      \delta^\sharp=\widetilde D                         \tag{4}
$$
with precisely the lift used in trace-elliptic §3. If independence is not imposed, one may formulate the arithmetic input using $\delta^\sharp$ itself, without dropping a possible residual torsion term.

Choose a geometric point $Q$ of $B$ with $\lambda Q=\delta^\sharp$. Then
$$
                              p-Q
$$
is fixed by $\sigma$. Its Galois displacement for the original torsor is $-(sQ-Q)$, with values in $B[\lambda]$. On the twisted affine torsor the displacement is **the same**, since $s(p-Q)$ is also fixed by $\sigma$. Thus, up to the harmless common minus sign, its class is the image in $H^1(k,N_t)$ of
$$
           x=\partial_{\lambda:N\to N^\chi}\widetilde D
                   \in H^1(k,N[\lambda])
                   = H^1(k,N_t[\lambda]).
$$

In particular it is not necessary to reconstruct a collinear triple on the ternary cubic from the lattice point. If the arithmetic argument achieves
$$
     C_t(k)\ne\varnothing,\qquad
     x\in\partial_{\lambda:N_t\to N_t^\chi}N_t^\chi(k),
$$
the affine torsor has a rational point by the Kummer sequence. This gives a point of $\mathscr P_t$ and §1 applies. This is exactly the simultaneous target of trace-elliptic §5, with cubic twist convention reversed if necessary on **both** factors; replacing a freely variable parameter by its inverse preserves this condition.

The proof of sufficiency is independent of the ranks of the modular abelian surface in the Fano threefold. The graph line gives a rational origin before twisting, and the translated threefold $p+B$ remains stable under every scalar twist. In particular the modular factor never needs an odd parity argument here.
