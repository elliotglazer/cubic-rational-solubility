# C17. Exact local Kummer criteria for the trace model

This sequel uses [result.md](result.md), §§3–5 and 9. In particular the fixed geometric surface has the unique order-three subgroup, moving plane U of determinant three and primitive eigenaxes of norm three. The present argument also works whenever this moving-plane description and the norm model hold. It imposes no finiteness of Tate–Shafarevich groups.

Fix the cubic
$$
  X_D:\ N_D(u)+H(z,l)=0,\quad l=-\operatorname{Tr}_D(u)/3,\qquad
  H(z,l)=p z^3+z l^2+r l^3,\quad G=H-l^3.
$$
D varies over cubic étale algebras over a number field. As in the memo let $J_0(z)=H(z,1)+\operatorname{disc}(H(z,1))/(27p^2)$. To avoid conflict with the new scalar t the trace coordinate is now l. Write $Y_{D,t}:F_D=t w^3$ and $T_{D,t}=\operatorname{Alb}^1(S_{D,t})$ for the Fano Albanese torsor of the threefold. Its local solubility says exactly that the mark is locally Kummer. The set of bad places below is fixed by p,r, **independent of D and t**. Exclude residue characteristics two and three, bad reduction of the split-D Jacobian, nonintegral coefficients and bad reductions of all three binary cubics including degenerate leading coefficient. One may enlarge this fixed set freely.

## 1. The local classification

At any other finite place v write k for the completion and $[t]$ for a local cube class.

* If D is a totally ramified cubic field, choose $A\in k^\times$ with $D=k(\sqrt[3]A)$ and $3\nmid v(A)$. Then
$$
 T_{D,t}(k)\ne\varnothing
 \quad\Longleftrightarrow\quad
 G(z,1)\text{ has a residue root and }[t]\in\{[A],[A]^{-1}\}.
$$
* Otherwise a unit cube class, meaning $3\mid v(t)$, always works. For $3\nmid v(t)$ the precise condition is either that D and H both have a k-factor of degree one, or that neither has one and $J_0$ has one.

Here a tame totally ramified cubic field admits the asserted presentation: for a uniformizer a of D scale it by a principal unit to make $a^3/\pi$ an element of k, using the common residue field and Hensel's lemma on the principal units. This argument is unchanged over finite extensions of the given ground field at good places.

### A reduction to finite-order actions

Use the split-D, untwisted variety and its Jacobian J. Choose one branch line L as a geometric origin on its Albanese torsor T. The coset
$$
              \mathscr T=a(L)+J[3^\infty]
$$
is independent of L by the residual computation of `mastergeo.tex`. Inertia at a good place of these fixed data acts trivially on this coset, since it fixes the branch lines and acts trivially on prime-to-residue-characteristic torsion of the good Jacobian. The choice of ordering of D and cube root of t transports the Galois action to the fixed variety by the corresponding coordinate permutations and deck twists. These preserve the coset, so at every twist local solubility is equivalent to a Galois-fixed element of this coset. For the nontrivial direction, given a rational point on the torsor, its difference from the chosen geometric branch origin has triple defined over k. In the local abelian group, every element is a sum of a rational three-primary torsion point and three times a rational point. This follows by taking a sufficiently small open pro-residue-characteristic subgroup. Subtract the latter rational point on the torsor. The resulting difference is three-primary torsion.

### Total ramification

Write B for the geometric D-rotation and $\sigma$ for the deck generator. The B-fixed locus of $\mathscr T$ is empty. Indeed the displacement of the chosen branch origin on J belongs to $J[\lambda]$. In the marking of [result.md](result.md) §9 use $d=(1,1,0)$ and choose the reference line $\ell_{12}(0,0)$. Its displacement under B is
$$
          -e_1+e_2\bmod Z,
$$
whereas $(B-1)J=U$ has $U[\lambda]=\langle z,d\rangle$. This mismatch cannot be corrected by changing the origin. Thus unit t is impossible, since then inertia acts by B.

For ramified t the inertia image on the coset is generated, up to choices of orientation, by
$$
                        R=B\sigma^c,\qquad c=\pm1 .
$$
Indeed three-inertia is tame cyclic and each projection is onto. For each valuation there is an explicit working representative when G has a residue root. In a local pure cubic basis the model is
$$
                A x^3+A^{-1}y^3+3lxy+G(z,l)=0,
$$
by writing $u=\sqrt[3]A\,x+(\sqrt[3]A)^{-1}y-l$. Lift the root to $z_0\in k$. On the threefold put $z=z_0l$ and either $y=0,\ x=w$ for $t=A$, or $x=0,\ y=w$ for $t=A^{-1}$. This gives a k-line and a point of the torsor. Conversely if G lacks a residue root, the surface has no local point by §4 of the memo. Any k-point of the torsor would give one by `fano:point`.

For residue cardinality two modulo three all unit classes are cubes. Suppose therefore that k contains the cube roots of unity. For one of the working representatives let P be a fixed point in $\mathscr T$ under both R and the transported Frobenius $\Phi$. These actions commute with $\sigma$. In the k-Kummer D-basis the Galois permutations are rotations, so $\Phi$ preserves the R-fixed part.

Put $V=U^\perp\subset J$ for the connected polarized complement. The connected part of $J^R$ is one of the two norm-three elliptic axes E of U. Indeed R acts as $\sigma^c$ on V, and exactly one eigenvalue of B on U is cancelled. Its component group is
$$
        \mathcal F=\pi_0(J^R)=V[\lambda]/Z.
$$
For the order calculation use the map $E\times E^\perp\to J$. The kernel of $R-1$ on $E^\perp$ has order $3^4$, since all four complex eigenvalues are nontrivial cube roots. The intersection $E\cap E^\perp$ has order $3^2$, by the restricted polarization degree. Thus $\mathcal F$ has order nine. The subgroup $V[\lambda]$ has order 27 and meets E exactly in its first kernel Z, proving the formula. The same component quotient is obtained on three-primary torsion, since the kernel on $E^\perp$ is three-primary.

In particular the deck action on $\mathcal F$ is trivial, and $\Phi$ acts semisimply with eigenvalues in $\{1,-1\}$. In fact $V[\lambda]=U[\lambda]^\perp$, so $V[\lambda]/Z$ is precisely the $h',j$ plane of §9, on which only the permutation signs act. Consider the class
$$
                    c_0=[\sigma P-P]\in\mathcal F .
$$
It is fixed by $\Phi$, and nonzero. If zero, the component P+E would be preserved by $\sigma$. On the elliptic axis $\sigma-1$ is surjective, also on three-primary torsion, so there would be a point fixed by both $\sigma$ and R, hence by B. This is impossible.

Changing the scalar by a noncube unit leaves R unchanged and replaces $\Phi$ by $\sigma^b\Phi$, with $b=\pm1$. A rational point in the new coset would imply
$$
               b c_0\in(\Phi-1)\mathcal F .
$$
The fixed vectors of a semisimple action meet this image only in zero. Thus no other unit phase works. This proves the first criterion.

### All remaining local cubic algebras

If D has a ramified quadratic factor, pass to its splitting quadratic field. The torsor class has order dividing three, so restriction detects vanishing. The two fixed cubics have unramified roots there, and the criterion in terms of linear factors is unchanged since a transitive cubic action stays transitive on any subgroup of index prime to three. We may thus assume that D is unramified.

For unit t the Jacobian has good reduction after the unramified descent and the marking is unramified. It dies locally by the unramified Kummer condition, or by Lang's theorem on the special fibre and Hensel lifting. For ramified t inertia acts by the deck group. Its fixed coset is $a(L)+M$ since the branch point is deck fixed. Existence is equivalent to Frobenius having a fixed point on this affine space. It suffices to test the three-part of that cyclic action. If the latter fixes a point, average its translates by the complementary cyclic group in the affine space over $\mathbf F_3$.

In the formal marking of §9, a rotation $r_v$ fixes some point of this affine space if and only if it is trivial or has support one. Indeed for $v\ne0$ its linear difference image is $\langle v,z\rangle$ and the translation is $(-v_1,v_2,0)\bmod Z$. Membership holds precisely for support one. These are the three axes $J_0,D+H,D-H$ by §9. The three-part of a permutation on any one of the triples is nonzero precisely when that triple has no k-point. This gives the stated criterion, including nontrivial signs.

## 2. An obstruction to omitting the mixed surface

In the common first-kernel case $b=0$ of §9 one has
$$
               C[\lambda]=Z+\langle d,h'\rangle .
$$
Thus after restricting to the rotation group the literal line mark of $\ell_{12}(0,0)$ lies in $C[\lambda]$. Nonetheless it **cannot** be made locally Kummer in C at a good totally ramified D-place, on any scalar twist. We may pass to unramified extensions to trivialize the fixed data and to include $\mu_3$. Unit t already fails on J.

For a ramified t the inertia generator on the three pure eigenaxes is the product of B with a common nontrivial deck power. In particular it is the identity on one of $w_+,w_-$. On C there is an integral homomorphism to this elliptic factor given by $\lambda$ times the corresponding coordinate projection in the three primitive axes, since $w_0,(w_+-w_0)/\lambda,(w_--w_0)/\lambda$ are a basis at three. It suffices to use this map on the three-primary module. The middle component of $\eta(B)$ is a nonzero multiple of $h'$, hence of $s=(w_++w_--2w_0)/\lambda\bmod Z$. Under either of the two indicated projections it has nonzero image. But an inertia coboundary must project to zero on the inertia-fixed axis. This proves the failure. The projection used here need not extend integrally to J, precisely why this conclusion is compatible with the explicit lines in §1.
