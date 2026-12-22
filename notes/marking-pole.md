# A degree prime to three marking killing the pole coordinate

21 December 2026, geometric argument. This is a variant for smaller line groups. It does **not** give an arithmetic solution on its own. The extra condition of local solubility of the selected plane cubic and the smaller translation image both require separate arguments. In particular one cannot directly apply elliptic.tex or jet.tex at such a mark.

## Result

Let $X/k$ be a smooth cubic surface without Eckardt points over a number field. Assume that in the integral Eisenstein marking of elliptic.tex, the line image consists of pure rotations of the three coordinates, possibly also with the simultaneous negative conjugation, and **no permutation**. The cyclotomic character need not be tied to the line action. Let $S$ be the resolved quartic of equianharmonic planes of geometry.tex, $H$ its plane hyperplane class, $B$ its ordered vertex surface (the resolved $B_{\rm ord}$ before blowing up tacnodes), and $V=B/\langle(23)\rangle$ the surface remembering the first vertex. Resolve also the indicated extra nodes on $V$. Write $L$ for the vertex hyperplane class pulled back from $V$.

There is a smooth geometrically integral projective surface $T$ finite of degree three over $V$, with the following properties.

1. Over a smooth good marked section, a rational lift to $T$ is equivalent to vanishing of the pole coordinate $\gamma=l(b)$ of the translation cocycle of geometry.tex and elliptic.tex. 
2. The intersection of two $k$-divisors on $T$ has degree prime to three. In particular one can choose such a lifted mark over an extension of degree prime to three.
3. One can impose Hilbert irreducibility in this choice, in particular retain all the remaining geometric translations on the Kummer label space and the independent sign of the binary cubic. One can also realize finitely many prescribed auxiliary open conditions at **one** completion above each chosen place when they are locally nonempty on the appropriate curve. No claim about all completions above indicated bad places is made.

## Construction and arithmetic meaning

Use $\lambda_d=\zeta_d-\zeta_d^{-1}$ internally, $\lambda=\sigma-\sigma^{-1}$ externally. Take $r=\lambda_d e_1\in R_X$. It has norm six. For every Galois element $g$ one has $g r-r=3d_g$ with $d_g\in R_X$: indeed $\lambda_d(\zeta_d^a-1)$ is a multiple of three in the Eisenstein integers and negative conjugation fixes $\lambda_d$. Over the smooth part of $S$ let $E$ be the relative Jacobian and $P_s$ the restriction of the degree-zero class $s\in R_X$. Over a geometric field take the cover whose coordinate $R$ satisfies
$$
                  \lambda R=P_r,\qquad R\in E^\chi .
$$
Descend with the modified action $R\mapsto gR+\lambda P_{d_g}$, using $gR$ in the quadratic twist. This respects the equation since $\lambda^2=-3$ and the $d_g$ are a cocycle. Write $S_\gamma$ for this normalization over $S$.

The evaluation at $r/\lambda$ in geometry.tex identifies this three-point space with the pole quotient of the division torsor. In detail choose $y$ in the fibre there with $\lambda' y=f_O$ and write $R=y(r/\lambda)$. For any conjugate flex the evaluations at roots give the same $P_s$. Since $3/\lambda=-\lambda$ we have
$$
 (g y)(r/\lambda)=g R+\lambda P_{d_g}.
$$
Here $gR$ includes $\chi(g)$, and the extra term follows from $g^{-1}r=r-3g^{-1}d_g$. On the kernel, evaluation at $r/\lambda$ is pairing with $z=\lambda_d e_1\bmod 3\Lambda$, a nonzero multiple of the pole projection. In particular the associated class vanishes exactly when $\gamma=0$.

Write $Z$ for the normalization of $B\times_S S_\gamma$. Over an algebraic closure it is connected and étale over $B$: this is exactly the unramified degree-three cover of the root $r$, nonzero by the five-character calculation in geometry.tex. The involution $\tau=(23)$ acts on $Z$ by the first factor. It acts by inversion on the cyclic deck group of $Z/B$, by the sign action on the kernel (an odd permutation inverts the translation $\operatorname{diag}(1,\zeta,\zeta^2)$). The quotient
$$
                         T=Z/\langle\tau\rangle
$$
is smooth, since at a fixed point the action on the tangent space is the same reflection as on $B$. This includes the tacnodes. It is the normalization of $V\times_S S_\gamma$. All constructions used for $T$ are defined over $k$.

Geometrically $H^1(T,\mathbf F_3)=0$. Indeed a connected degree-three cyclic cover of $Z$ yields a three-group cover of $B$ on taking the Galois closure over $B$ (intersect the three conjugate kernels). Thus every such character comes by restriction from the elementary abelian maximal pro-three quotient of $B$ of geometry.tex. The involution negates that character space. Pullback on $H^1$ from $T$ is injective by the prime-to-three degree, so there are no characters on $T$. In particular $\operatorname{Pic}^0(T_{\bar k})=0$ and there is no geometric three-torsion.

## A geometric divisor of plane degree 24 and vertex degree 32

On $T_{\bar k}$ take $D$ to be the intersection divisor of $R$ and the zero section, with multiplicities given by the Néron model at every codimension-one point. This includes possible coincidences on the identity sheet along the boundary. These sections are generically distinct by the nonzero height of $P_r$, and the intersection has finite support in codimension one by spreading over a common good open and including its finitely many boundary divisors. Put $\Delta$ equal to the reduced inverse image on $T$ of the ramified sheets of $S_\gamma$ over the generic cusp divisor, taking its closure. The key numerical identity is
$$
                              3D\equiv \Delta .
$$
We give details because unweighted branch intersections would give the wrong divisor.

Intersect with a general smooth complete curve $C$ of any sufficiently ample system on $T_{\bar k}$. It avoids all crossings, tacnodes, and special isolated points, and cuts the smooth boundary transversally. The elliptic surface over $C$ is the family of plane cubics, with a geometric line section as origin. At each cusp the map to $S$ has ramification index one or two. Thus the singular fibres on the minimal regular model are II or IV respectively: a transverse type II cubic has local $j=0$ equation $y^2=x^3+t$ up to units and changes of frame, and quadratic base change resolves an $A_2$ singularity. The Hodge degree is $H\cdot C$. For example the discriminant divisor on $S$ is $6H$ for the cusp locus with multiplicity one (Gauss degree or degree-twelve discriminant with multiplicity two). After pullback, its double has order two or four at the indicated fibres and is already minimal. Equivalently the relative dualizing sheaf before the crepant resolutions is the pullback of $H$ by adjunction on $X\times C$.

The height of $P_r$ on this surface is $6H\cdot C$. Indeed pull back $r$ by the incidence map to $X$, generically of degree $H\cdot C$. It is orthogonal to the fibre components because all fibres before resolution are integral and the exceptional components are contracted. As in geometry.tex the negative square gives the height and multiplication by $\lambda$ scales this height by three. Hence $R$ has height $2H\cdot C$.

Over a transverse type II cusp exactly one $\lambda$-division is defined over the original strictly henselian trait, with specialization in the smooth additive group. It stays in the identity component on quadratic base change. The other two differ from it by the nonzero elements of $E[\lambda]$. These specialize in the two nonidentity components of type IV: the identity component and formal group have no three-torsion in residue characteristic zero. Consequently the correction for $R$ is $2/3$ precisely on $\Delta$, and zero elsewhere. This follows also by inverting the negative $A_2$ intersection matrix. The two sections $R,0$ have self-intersection $-H\cdot C$ by adjunction. They have intersection $D\cdot C$ by definition: the sections and the regular model at each generic boundary component spread out on an open containing its generic point by the transversal models above. A general curve avoids the finitely many exceptional points of this description. Correcting the difference $[R]-[0]$ by vertical divisors to be orthogonal to each component gives
$$
       2H\cdot C = 2H\cdot C+2D\cdot C-\tfrac23\Delta\cdot C .
$$
This proves the asserted numerical identity.

To compute intersection numbers, let $\Gamma_1$ on $B$ denote the curve where the marked first vertex survives, and $\Gamma_2,\Gamma_3$ the others as in geometry.tex. On $V$ write $G_u,G_r$ for the unramified and ramified sheets over the generic cusp. Then $\Delta$ pushes down to $G_u+2G_r$ by the simultaneous simple ramification (over the two ramified sheets a double base change separates them). Equivalently each side is the pullback to $V$ of the reduced cusp curve as a divisor. It has class $6H$. Thus with $L$ as above,
$$
         3D\cdot L=6\cdot16=96,\qquad
         3D\cdot H=6\cdot12=72 .
$$
This computation takes place on the resolved models too: none of the additional nodes lies on the cusp curve.

## Descent of the divisorial degree

As $\Delta$ is defined over $k$, the numerical class of $D$ is invariant. Numerical equivalence differs from linear equivalence by a finite group of order prime to three here: $\operatorname{Pic}^0=0$, the numerically trivial classes are torsion and there is no three-torsion. Thus $mD$ is Galois invariant as a line bundle for some positive $m$ prime to three.

In fact its Brauer obstruction has order prime to three. For any invariant geometric bundle $N$, the order of its obstruction divides $\chi(N)$. Indeed each nonzero cohomology space has semilinear transport with scalar factor set representing the obstruction, so taking determinants kills that class by its dimension. Both $N=mD$ and $N+L$ have the same obstruction. Their Euler characteristics differ by
$$
            mD\cdot L+(L^2-L\cdot K_T)/2.
$$
Here $L^2=24$ and $L\cdot K_T$ is a multiple of three. For the latter, apply ramification to $T\to V$. It has one simple ramification divisor mapping birationally to $G_u$, and no other codimension-one ramification. The pullback of $K_V$ contributes a multiple of three. Also $L\cdot G_u=72$ on $V$, since on $B$ one has $3L=2(\Gamma_2+\Gamma_3)$ by the divisor of the cubic evaluated on the first vertex, and $\Gamma_1$ meets each of the other two transversally at the 54 tacnodes. The map $\Gamma_1\to G_u$ is birational. Therefore the Euler characteristic difference is $32m$ modulo three, a unit. Multiplying by a further integer prime to three descends the bundle to $k$. This gives a genuine $k$-line bundle $N$ on $T$ with $L\cdot N$ prime to three.

## Hilbert condition and remaining difficulty

Choose a very ample $k$-bundle $A_0$ and a smooth geometrically integral general member $C$ of $|N+3m_0 A_0|$ for sufficiently large $m_0$. All desired connected covers of the open remain connected after taking the curve, by Bertini irreducibility or Lefschetz on the open. Use a high linear system on $C$ of class $L+3m_1 A_0$ (restricted to $C$). Its degree is prime to three. Hilbert irreducibility applied to a general pencil on $C$ and the selected finite covers gives an irreducible divisor of that degree retaining the images. This works with weak approximation on the pencil parameter or on the entire linear system. On the linear system one can force a local root near a chosen unramified zero at any finite list of completions. To ensure such points in advance first impose the corresponding open conditions on the curve $C$ by weak approximation and jet separation, retaining a general global member.

For clarity, the retained geometric translation group is exactly the kernel of the pole coordinate. Over an ordered section, the five root Kummer characters are independent, and adjoining $R$ removes precisely the character $r$. The flex character is independent even here: on the ordered vertex surface it is the class of $\Phi(v_3)/\Phi(v_2)$ modulo cubes, ramified on $\Gamma_2,\Gamma_3$ whereas the root characters are unramified. The sign double cover is $Z/T$, which stays geometrically connected. These facts allow the required Hilbert conditions simultaneously with disjointness from finite constant fields.

A limitation is that $N\cdot H$ and $L\cdot H$ on $T$ are both multiples of three. Hence the simple plane-incidence argument using all intersections with the family of planes through a prescribed local point of $X$ does not automatically give local solubility at **all** completions above the old bad places in this construction. In addition, killing the pole changes the affine translation group; the diagonal variation and Prym steps must be revisited before using such a mark. No assertion of solubility even for pure rotations follows just from the geometric calculation.
