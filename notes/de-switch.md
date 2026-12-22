# Removing mobile classes from the two branch Selmer groups

Working proof. Coordinates and maps as in prym.md. Use the geometric group of vertex-slice.md sections 8–10. Write $B=S_n^3\rtimes S_3$, $\chi$ cyclotomic, $\epsilon$ sign on the blocks, $6\mid n$ large. Write $T=J_D[3]$, $S\subset T$ for the ambient isotropic subspace $\epsilon V$ where $V$ is the five-dimensional root quotient. Put $U=\mathbf F_3^{\Omega,0}/\langle1\rangle$. Assume full Weyl action independent of $B$ and $\chi$, the geometric translation statements below and a large variable symplectic space.

## Branch cohomology

Let $w=(1,-1,0)$ constant by blocks. Its image spans $\epsilon\subset U$. Every nonzero $B$-submodule of $U$ contains this line. If coordinates within a block differ, a transposition and conjugation give all within-block differences, including all three block sums. Otherwise the submodule lies in $\mathbf F_3^3/\langle1\rangle$ where transposition differences give the assertion. The standard dot product on $U$ is nondegenerate. A single letter difference between blocks pairs nontrivially with $w$.


We have $H^1(B,U)=\langle\eta\rangle$ of dimension one. In the degree exact sequence for the permutation representation the invariant degree map is zero. The stabilizer of a letter has no quotient of order three, so Shapiro gives the class of a letter as generator in the kernel-of-degree module. The quotient by constants retains this group by $H^1(B,\mathbf F_3)=H^2(B,\mathbf F_3)=0$. For degree two use the extension by three symmetric groups and the fact that each symmetric group has abelianization and Schur multiplier of order prime to three. With independent $\chi$ the twisted inflation group is zero. On adjoining the Weyl and symplectic data there are no extra inflation classes: the pointwise stabilizer of $S$ in the symplectic group is perfect. Its Levi group is perfect, the shear group has no coinvariants under it, and shear commutators span the center of the unipotent radical. The Weyl group abelianization has order two.


Assume the cover action on $W$ over the linear data has translation kernel $\operatorname{Hom}(U/\langle w\rangle,S^\perp)$. On adding the affine lifts defining $\tau$ there may be a projection for the marked origin into $T/S^\perp$, which is simple nontrivial under the Weyl action and hence has no maps to $U$ or $U^\chi$. The translations for $W$ have no coinvariants under the pointwise symplectic stabilizer. Its action on the variable symplectic subquotient has no coinvariants and shears give all the residual $S$. 

In fact the remaining $S^\perp$ of marked-point translations is independent. To see this, work over the geometric base (fixing ambient data). The translation group in the relative extension, enlarged by the marked point, is contained in $\operatorname{Hom}(\mathbf F_3[\Omega]/K,S^\perp)$, where $K$ is spanned by the differences of the three block sums. It projects onto $\operatorname{Hom}(\mathbf F_3[\Omega]^0/K,S^\perp)$ by the relative monodromy assertion. Project modulo $S$ and apply equivariance under the independent symplectic Levi factor. The resulting subspace is the tensor of the variable symplectic module with a submodule of $(\mathbf F_3[\Omega]/K)^*$. This uses absolute simplicity and semisimplicity of a direct sum of copies of one simple module. The latter submodule must be full since any proper one would give a fixed degree-one element of $\mathbf F_3[\Omega]/K$ under $S_n^3$. Invariance modulo $K$ forces constant coordinates within each block by individual transpositions, and such vectors have degree zero. Shears supply the entire missing $S$-valued summand.


Consequently neither of the two inflation computations for $U,U^\chi$ gains any classes. If $z$ is a class outside the indicated inflation subspace, restricting to the absolute subgroup fixing all the finite data gives a homomorphism with nonzero image, hence containing $w$ in the corresponding twist. This direction is still available with any fixed exponent-three ray class constraint: the commutator with an element acting by $-1$ on the line realizes the same range on that line. The underlying finite data admit no abelian quotient of order three by the same perfectness and coinvariant arguments.

If the ambient part of the marked shift is itself needed to be zero at Frobenius, this can be imposed. Its values on the kernel of the linear and branch actions are either full in $T/S^\perp$ or zero by absolute simplicity. In the latter case it inflates from the group of these actions. Since the symplectic stabilizer is perfect and acts trivially here, and the quotient contains a central $\chi$ acting by $-1$, this inflated cohomology vanishes. Thus one may choose coordinates making the ambient component zero in that case too. The unmarked relative projection to the ambient component is assumed split by the retraction of vertex-slice.md section 10.


## One-sided switches

Use $\chi(F)=-1$ throughout. For a $d$ switch choose $\epsilon(F)=1$, cycles $1,n-1$ on each block. Then $u=4,u'=0$. For an $e$ switch choose $\epsilon(F)=-1$, transpose two blocks with cycles $2,2(n-1)$ on their union, and cycles $1,n-1$ on the remaining block. Then $u=u'=2$. Each of these permutations has order prime to three, and fixes a letter. In the case $\epsilon=-1$ the two-dimensional minus eigenspace contains $w$ and the plus eigenspace does not. In the case $\epsilon=1$ the four-dimensional plus space contains $w$. In either case the appropriate eigenspace has nondegenerate pairing. Choose a vector $x$ in it with $x\cdot w=1$.

On the 27 lines let $F$ act as an order-three elliptic element $g$ with only the hyperplane class $H$ fixed over $\mathbf Q$. Such an element comes, for instance, from the cyclic cubic cover of the plane attached to the Fermat cubic. Its quotient is the plane and rational invariant divisor classes descend by the norm. For a line $L$ the class $[gL-L]\in V_g$ is nonzero. Otherwise one could subtract a degree-zero divisor from $L$ and obtain a divisor $L'$ of degree one with $(g-1)L'$ a multiple of $H$ modulo three. This contradicts
$$
(g-1)^2L'=(1+g+g^2)L'=H\pmod3.
$$
Here $H$ is primitive and its square is three.


Use a splitting $T=S\oplus T_0\oplus S^*(1)$ with $T_0$ symplectic. Choose $F$ respecting it, acting by $\epsilon g$ on $S$ and by the required contragredient on $S^*(1)$, with ample $+1,-1$ eigenspaces on $T_0$ (opposite signs on a symplectic basis). By Section 10 of vertex-slice.md the connecting map
$$
a_\delta:U^{F=\delta}\longrightarrow T/(F-\delta)T
$$
at $\delta=\epsilon(F)$ sends $w$ to a nonzero multiple of $[gL-L]$ in the $S$ summand. By translations prescribe all other values in the $S^\perp$ part of the target. Choose kernel $\langle x\rangle$ on this sign and zero on the other. Arrange also $\tau(F)=0$ using the fixed letter, by the last independent translation.

At such a good prime multiply the parameter by an element of valuation one modulo three there, of zero valuations modulo three away, a cube at protected places. This uses the ray class restriction above. Local solubility of the covers follows from a fixed branch point and Hensel, and that of the companion plane cubic from the fixed root. Vanishing of $\tau(F)$ gives local Kummer solubility for $dj$.


By Section 3 of prym.md, for a $d$ switch the new $d$ condition is a hyperplane in the old unramified condition. This hyperplane is the annihilator of $x$, since the connecting map from the ordinary dual kernel sequence has image the transpose image of $a_+$ under the Frobenius invariant/coinvariant pairing. The $e$ condition gains a line and retains its old subspace. The $e$ switch is the reverse, with $a_-$. For any targeted old class outside the indicated inflation subspace, prescribe that it is nonzero on $x$, using $w$ as above. Poitou–Tate then shows that the targeted Selmer group drops by one while the other is unchanged.

Iteration reduces the branch groups to $\langle\eta\rangle,0$ as long as $\tau$ is initially locally Kummer and the marked cover data are as assumed. This alone is **not** a simultaneous solution. These primes can enlarge the induced conditions along $S$ in the polarization Selmer groups. They also change the companion elliptic isogeny groups. Any use of this reduction must separately resolve both issues.

