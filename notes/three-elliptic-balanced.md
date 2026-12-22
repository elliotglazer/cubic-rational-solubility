# Balancing the neighbor Euler characteristic

21 December 2026. Research draft supplementing three-elliptic.md and neighbor.md. This is a conditional arithmetic construction for the full rotation case, including an obstruction at old places. The old-place hypotheses, especially at wild places above three, are not being claimed for a general surface.

## 1. Setup and local obstruction

Use the full rotation, cyclic permutation field $L/k$, signs, twists and affine data of three-elliptic.md §§1,6, and the lattices $M,T$ of neighbor.md. Write $A,B,C_\pm,D_\pm$ as in the former note. Thus $T$ is the restriction of the product of the two curves with $\lambda$ kernel $\epsilon$, and $T^\chi$ uses the two curves with kernel $\epsilon\chi$. In particular $D_\pm$ are for $T$, and $C_\pm$ for $T^\chi$. In this note $r=\dim A-\dim B$ and $s_\pm=\dim C_\pm-\dim D_\pm$. We take $s_+=s_-=s$. The aim is
$$
 A=\langle c\rangle,\quad B=0,\quad
 C_+=C_-=\langle\gamma\rangle,\quad D_+=D_-=0,\quad
 \kappa_\pi=-2,\qquad \pi=\lambda:M\longrightarrow T^\chi. \tag{1}
$$
Here and below $\kappa$ is Selmer dimension minus Cartier-dual Selmer dimension. For an isogeny with rational 3-primary kernel points and dual-kernel points both absent this is the sum of the local logarithmic cokernel-to-kernel ratios. Globally these point groups vanish by the independent involution acting as minus one.

Put $U=M\cap T$, $J=M+T$ in the lattice sense. The inclusion isogenies are
$$
 a:U\longrightarrow T,\qquad b:U\longrightarrow M,\qquad
 b':T\longrightarrow J,\qquad f:M\longrightarrow J .
$$
They are dual in pairs $(a,b')$ and $(b,f)$, using the product form on $T$ and the principal form on $M$. In $J/U$ the two submodules $M/U$ and $T/U$ are respectively $\epsilon$ (the pole) and $\epsilon\chi$ (the residue sum). Indeed the underlying Tate lattice modulo $\lambda$ carries $\epsilon\chi$, and the pole multiplies its sign by $\chi$. The $\pi b=\lambda_T a$ square gives
$$
 \kappa_\pi=-(s_++s_-)-\kappa_{b'}+\kappa_f. \tag{2}
$$
It is important to count **both** elliptic factors here.

For a place $v$, let $H_{D,v}^{\pm}\subset H^1(k_v,\epsilon)$ be the preimage under restriction to $L\otimes k_v$ of the $D_\pm$ local condition. Write $H_{C,v}^\pm$ similarly. The $b'$ condition is precisely
$$
 H_{b',v}=H_{D,v}^+\cap H_{D,v}^- .
$$
Indeed $J/T\subset T[\lambda]$ is the pole diagonal with opposite signs in the two triples. For a subkernel $K\subset T[\lambda]$, a class in $H^1(K)$ meets the corresponding Kummer condition exactly when its image in $H^1(T)$ vanishes, equivalently its image in $H^1(T[\lambda])$ is Kummer. Apply local Shapiro. Let $W_v$ be the Kummer image of $U\to J$ in $H^1(k_v,\epsilon)\oplus H^1(k_v,\epsilon\chi)$. Its projections are $H_{b',v}$ and $H_{f,v}$ by naturality. Set
$$
 e^\pm_v=\dim H_{D,v}^\pm-\dim H_{b',v},\qquad
 e'_v=\dim H_{b',v}+\dim H_{f,v}-\dim W_v.
$$
These are nonnegative. The duality of $U$ and $J$ identifies $U\to J$ with its dual. Therefore $\kappa_{U\to J}=0$ and the global dimension formula gives
$$
 \boxed{\quad\kappa_\pi+s_++s_-+2\kappa_{H_D^\pm}=\sum_v (2e_v^\pm+e'_v).\quad} \tag{3}
$$
In detail, $\sum e'_v=\kappa_{b'}+\kappa_f$ and $\sum e_v^\pm=\kappa_{H_D^\pm}-\kappa_{b'}$, since the comparison uses the same underlying modules, including at infinity and above three.

At (1), $\operatorname{Sel}_{H_D^\pm}=0$ by restriction injectivity and $D_\pm=0$, hence $\kappa_{H_D^\pm}\le0$. Equation (3) forces both $\kappa_{H_D^\pm}=0$ and $e_v^+=e_v^-=e'_v=0$ **at every place**. Thus any positive old defect is a genuine obstruction to (1) with those old local conditions. In particular an unlimited supply of conversion primes cannot offset a positive local defect.

Assume 3-primary Sha finite. The elliptic part of (1) gives vanishing of the 3-primary Sha groups of the elliptic factors in both grades by duality and square order. For example if the dual Selmer vanishes, the dual isogeny is injective on Sha, the primary isogeny is surjective there and its kernel has order at most three. The two group orders are squares, forcing that kernel to vanish, and the composite is multiplication by $-3$. Hence $\operatorname{rk}T(k)=2$, $T^\chi(k)=\lambda_T T(k)$ on the 3-part. Every point of $T(k)$ lifts through $a$ there, since its obstruction is the projection of its two $C_\pm$ Kummer classes by the residue sum on the half-difference, i.e. a linear combination of corestrictions of $\operatorname{res}\gamma$, hence zero. Consequently $\pi M(k)=T^\chi(k)$ on the 3-part. The adjoint of $\pi$ composes with it to $[3]$ and the two ranks are two. As $[3]$ factors through $T^\chi$, the whole 3-primary Sha group of $M$ is killed by $\pi$. It follows directly from the isogeny Selmer exact sequences that
$$
  \log_3|\Sha(M)[3^\infty]|=\kappa_\pi+2 .
$$
This proves the asserted criterion for the grade $M$.

## 2. Flags on the induced modules

For $C$ use $V=\operatorname{Ind}_L^k\epsilon\chi$ and the flag $V_1\subset V_2\subset V$ of constants and augmentation plane. For $D$ replace the character by $\epsilon$. Each graded piece is the indicated one-dimensional character. For either sign take the following induced local conditions.

* $H$ is the preimage on $V_1$ already used in §1.
* $Y$ is the image in $H^1(V_2/V_1)$ of the preimage in $H^1(V_2)$ of the full local condition.
* $Z$ is the image by trace in $H^1(V/V_2)$.

When no confusion is possible use the same symbols for the resulting global Selmer groups. The dot product duality gives
$$
 H_C^\perp=Z_D,\quad Y_C^\perp=Y_D,\quad Z_C^\perp=H_D
$$
on corresponding signs. This follows by transpose for the projection and preimage maps in local Tate duality, including the kernels from degree zero. The Euler characteristics obey
$$
 \kappa_{H_C}+\kappa_{Y_C}+\kappa_{Z_C}=s .
$$
For an exact sequence $0\to K\to V\to I\to0$, the dimension of a preimage local condition plus the dimension of its image equals the dimension of the full condition plus $\dim H^0(I)-\dim H^0(V)+\dim H^0(K)$. The local invariant terms therefore cancel. Here the global invariant terms all vanish by the independent sign. Successive application gives the formula.

We will use the following exactness consequence. If all dual groups for the three graded pieces are zero, the global $C$ group has the indicated graded pieces, with surjection onto each successive quotient. Indeed the preimage submodule at each step has dual Selmer zero by the filtration, and Poitou–Tate gives surjectivity onto its quotient Selmer. More explicitly, a potential lift has a degree-two obstruction in the submodule, locally zero since the quotient condition is the image. Its localization kernel is dual to the everywhere locally zero degree-one classes for the dual submodule, which vanish. For a global lift the remaining discrepancies of the local conditions can then be corrected by a global degree-one submodule class, again by Poitou–Tate and the vanishing of the dual Selmer. All applications use the ordinary unramified conditions outside a finite set.

## 3. Old hypotheses and the balancing moves

Assume the initial $\chi$ splits at all bad and marked places, at the places over three, and at infinity. At unramified good places away from three the usual unramified conditions are understood. Thus $r=s=0$ initially. Also require the following.

1. At every old place, $H_D^+=H_D^-$ and $W_v$ is the product of its projections. These are precisely the zero-defect conditions of §1. By local identification when $\chi$ splits, $H_C^+=H_C^-$ as well. Write $h$ for the common initial Euler characteristic of $H_D^\pm$ and $H_C^\pm$, equal by the same local identifications. No equality of $Y^+$ and $Y^-$ is needed.
2. The nonzero $c,\gamma$ belong respectively to $A,H_C$. At old places exclude $\gamma$ from $B,Z_C^+,Z_C^-$, and exclude $c$ from each of $H_D^\pm,Y_D^\pm,Z_D^\pm$.
3. There is the Chebotarev freedom of three-elliptic.md §6 with full rotations and affine marking. We demand the literal vanishing of $b(F),c(F),\gamma(F)$ there on all new support primes, with $b(F)$ denoting the affine cocycle in that note rather than the present lattice isogeny.

Two old primes of the $\Gamma_2$ type in three-elliptic.md §§6–7 suffice for the exclusions in condition 2, provided the other required hypotheses hold. Take $\chi=\epsilon=+1$, $L/k$ unramified inert, $c$ ramified, $\gamma$ unramified nonzero over $k$ and $E$ a ramified cubic twist of a good curve. Use a pure permutation at the first prime, and a permutation with nonzero rotation sum at the second. At the first, over $L$ the new Kummer line is pure inertia (the Frobenius numerator over $k$ is multiplied by three). At the second the two slopes over $L$ are both nonzero due to the additional rotations. In the induced module over $k$, unramified cohomology is the top coinvariant, inertia the bottom invariant. Restriction on scalars kills unramified values and preserves inertia. In either case the middle image is unramified, since on the augmentation plane the unramified coordinate maps to zero in the whole module and surjects to the middle, and inertia is constant. Thus at the first prime $H$ is full and $Z$ zero, excluding $\gamma$ from $Z_C$. At the second $H=Y=Z$ are the unramified line, excluding $c$ from all $D$ pieces. The ramified $E$ line excludes $\gamma$ from $B$ at both.

For completeness, the local zero defects also hold at these two primes. The change of local logarithmic ratio for $\pi$ from the untwisted good situation is the dimension of fixed $\lambda$-torsion on $T^\chi$ minus that on $M$. Indeed inertia after ramification fixes exactly the $\lambda$-torsion within the 3-power torsion and the other factors of local points contribute ratio one. For the pure permutation these dimensions are 2 and 4. For the second they are 2 and 2. In the basis of three-elliptic.md §6, the second Frobenius fixes only the $z$ line in $\mathcal R$: a nonzero pole gives a difference of nonzero coordinate sum, and a nonzero constant vector of $e_i$ gives a nonzero $z$ difference. The local $H_D$ dimension increases by one in the pure permutation case and stays fixed at the second. All local $s_\pm$ contributions are unchanged. Comparing (3) before and after proves zero defects. This comparison can also be made purely locally using additivity of local logarithmic ratios, as the kernels in the exact sequences are unramified and unchanged. At a good unramified prime away from three, $W_v$ is unramified in the direct sum, so is a product.

At new primes write $P,N,N_0,Q$ as in three-elliptic.md §2. Add $P_0$ for a $P$ prime inert in $L$. Use $Q$ only with rotation vector $(0,1,-1)$ in some order. The changes are

| type | $\Delta r$ | $\Delta s$ | $\Delta\kappa_{H_C}$ | $\Delta\kappa_{H_D}$ | $\Delta\kappa_\pi$ |
|---|---:|---:|---:|---:|---:|
| $P$ | $-1$ | $3$ | $1$ | $-1$ | $-4$ |
| $N$ | $1$ | $-3$ | $-1$ | $1$ | $4$ |
| $P_0$ | $-1$ | $1$ | $1$ | $0$ | $-2$ |
| $N_0$ | $1$ | $-1$ | $0$ | $1$ | $0$ |
| $Q$ | $0$ | $0$ | $-1$ | $-1$ | $2$ |

At $P,N$ these are the usual full and zero local spaces in opposite grades. At $P_0$ the scalar $D$ character is trivial at Frobenius, so its entire cohomology is unramified and killed by restriction, giving unchanged $H_D$ and similarly for $H_C$ at $N_0$. The other scalar character has only inertia, now unrestricted. At $Q$ the three distinct slopes on either sign force $H_D=H_C=0$ locally. The middle conditions $Y^\pm$ are **unramified**: an inertia vector $(v_i)$ in the augmentation plane whose Frobenius vector also has sum zero obeys $\sum v_i=\sum d_i v_i=0$ for three distinct slopes $d_i$. Hence $v$ is constant, while the Frobenius vector $(d_i v_i)$ projects onto the middle. The $B$ condition is a ramified line. The $\pi$ column follows by the same fixed-dimension calculation as above. At $\chi=-1$ the rotation component can be eliminated by conjugating since $1+p$ is invertible for the relevant permutation $p$. On $M[\lambda]$ this leaves the sign action on $h,z$ and the $e_i$ from three-elliptic.md §6 and an extra $\epsilon$. On $T^\chi[\lambda]$ there are two permutation triples of sign $\epsilon\chi$. At $Q$, $M[\lambda]$ has four fixed dimensions and $T^\chi[\lambda]$ has six. In particular all new places preserve both zero-defect requirements. The $H$ and $Z$ conditions each remain identical across the two signs, by the table and local duality.

Choose once a $P$ prime, twice $N_0$, then $m\ge\max(2,h+1)$ primes $Q$ and $m-h-1$ pairs $P_0,N_0$. Pair the inert primes with opposite nonzero projections to $L$ and inverse ray classes. The Frobenius prescriptions including the affine conditions are compatible by three-elliptic.md §6. Twist by the product in the sense of the cube ray condition. This sets $r=s=1$ and both $\kappa_H=0$, preserves the old hypotheses, and makes $\kappa_\pi=-2$. Keep two of the $Q$ primes distinguished. In later moves keep the local twist fixed at every earlier prime.

## 4. Enlarging and then cutting the Selmer spaces

Add $n$ further $P$ primes. At each of them the $A$ and all three graded $D$ local conditions become zero, and the $B$ and all three graded $C$ local conditions become full. Choose enough to kill every graded $D$ Selmer group on both signs and reduce $A$ to $\langle c\rangle$, **even for the enlarged $A$ conditions allowing full cohomology at the two distinguished $Q$ primes**. This follows one dimension at a time by arbitrary evaluation at split primes on the scalar $\epsilon$ classes outside the line of $c$. Such a class exists whenever required by the old exclusions. None of the groups being cut can grow. Continue with arbitrary further $P$ primes of this kind so $n\ge3$.

Now $B$ has dimension $n$ and is injected in $H^1(k,\epsilon\chi)/\langle\gamma\rangle$. Moreover its local images at the two distinguished primes jointly surject to the two prescribed ramified lines. Indeed imposing zero there is dual to relaxing the $A$ condition, and the latter gave no increase. The Poitou–Tate dimension comparison proves the surjection. At the same stage the common $H_C,Z_C$ and the two $Y_C^\pm$ satisfy
$$
 \dim H_C=n,\qquad \dim Y_C^\pm=n+1,\qquad \dim Z_C=n .
$$
In fact each graded dual is zero, and the Euler characteristics follow from the table, duality and §2. In particular $\dim C_\pm=3n+1$ and the filtrations of §2 are exact on global Selmer groups.

Put $\mathcal H=H^1(L,\epsilon\chi)$, $N_\sigma=\sigma-1$, and $I=\mathcal H^{\langle\sigma\rangle}=H^1(k,\epsilon\chi)$ by inflation-restriction. As in three-elliptic.md, all spaces used for choosing functionals can be taken finite by spanning the relevant elements and their conjugates. Under Shapiro, $N_\sigma^2$ is trace followed by restriction. On the trace kernel, $N_\sigma$ is the middle projection followed by the inclusion of constants, up to a fixed nonzero scalar depending on the chosen generator and identification. Indeed these are equalities of maps on the induced module. The degree-zero invariants of the scalar character vanish, so the global cohomology on the augmentation plane injects in the whole cohomology. Hence on each $C=C_\pm$,
$$
 N_\sigma^2 C=Z_C,\quad
 N_\sigma(C\cap\ker N_\sigma^2)=Y_C^\pm,\quad
 C\cap I=H_C . \tag{4}
$$

## 5. Four simultaneous constraints over $\mathbf F_3$

Here is the elementary linear lemma required for the final primes. Let $A_1,\ldots,A_4$ be $n$-subspaces of a finite-dimensional $\mathbf F_3$ space with $\dim(A_1\cap A_2)\le n-2$, and let $D$ be an $(n-1)$-subspace. There exists a linear map to $\mathbf F_3^n$ which is invertible on every $A_i$ and injective on $D$.

Choose coordinate functionals successively, intersecting all subspaces with the kernel of each. At a stage of remaining dimension $j\ge3$ on the four subspaces, demand nonzero restriction to all four, to the current $D$ of dimension $j-1$, and to the current $A_1\cap A_2$ if it is nonzero. The probability of failure for a random functional is at most
$$
 4\cdot3^{-j}+3^{1-j}+1/3<1.
$$
The first two residual subspaces are thus disjoint by $j=2$. At that stage require nonzero restriction on the four planes and the residual $D$ line, costing at most $4/9+1/3$. For a functional nonzero on each of the first two planes, the two kernel lines there are independent uniform projective choices, four apiece. A final functional avoiding the four residual lines exists unless those lines are precisely the four lines of a common plane. To see this, three distinct homogeneous hyperplanes in the dual cannot cover it. Four can cover only if all contain the same codimension-two intersection: relative to one of them the other three must have disjoint complements outside it by counting. This gives the claimed pencil in the original space.

If the third plane equals either first plane, the bad pencil cannot occur. Otherwise its residual line in a bad pencil must be generated by a nontrivial mixture of the two independent residual lines. Each of the at most four projective lines in the third plane outside the two first planes determines at most one ordered pair of lines there by unique decomposition in the direct sum. Hence the unconditional bad-pencil probability is at most $(8/9)^2(4/16)=16/81$. The total loss is at most $4/9+1/3+16/81=79/81<1$. This proves the lemma.

Apply the lemma in $I/\langle\gamma\rangle$. Use the images of $B$ and $Z_C$, an arbitrary $n$-subspace of the image of each $Y_C^\pm$ (which has dimension at least $n$), and $D=H_C/\langle\gamma\rangle$. The images of $B$ and either chosen middle subspace meet in dimension at most $n-2$ by the surjective two-prime localization of $B$ and the unramified middle conditions at those primes. Here $\gamma$ is locally zero at both. Use these two spaces as the first pair. Lift the resulting map on the scalar space to a map $f:I\to\mathbf F_3^n$ killing $\gamma$. Its restriction to each $Y_C^\pm$ has a kernel line, say $\langle y_\pm\rangle$.

For each sign choose $\xi_\pm\in C_\pm\cap\ker N_\sigma^2$ with $N_\sigma\xi_\pm=y_\pm$, possible by (4). Neither vector is in $I$. Extend $f$ to the ambient space so that $f(\xi_\pm)$ lies outside $f(H_C)$ for **both** signs. Each failure set is an affine hyperplane in the space of extensions, so their union cannot exhaust it. For either sign, a class $u\in C_\pm$ with
$$
 f(u)=f(N_\sigma u)=f(N_\sigma^2u)=0
$$
then has $N_\sigma^2u=0$ by the trace condition, $N_\sigma u$ a multiple of $y_\pm$ by the middle condition, and thus $u\in H_C+\langle\xi_\pm\rangle$. Our extension and the condition on $D$ force $u\in\langle\gamma\rangle$.

As in three-elliptic.md §5, use the $n$ coordinate functionals for $n$ primes of type $N$ chosen simultaneously for the pre-change spaces. On $B$ and both $C_\pm$ the new local conditions are zero, so the common twist leaves exactly $B=0$, $C_\pm=\langle\gamma\rangle$. Its Euler characteristics restore $r=s=1$ and $\kappa_\pi=-2$. This proves (1) under the stated hypotheses.

## 6. Scope of the remaining old-place check

The construction uses no equality between the two middle local conditions and no requirement on the middle localization of $\gamma$. Outside the marked exclusion primes, the independent condition left to verify at a protected place with $\chi=1$ is the product condition on $W_v$ and equality of the two scalar preimages $H_{D,v}^+=H_{D,v}^-$. If both preimages are zero the product condition is automatic. At $v\nmid3$ where $\epsilon$ is nontrivial locally and $\chi$ splits, the scalar local cohomology vanishes by local Euler characteristic, so both requirements hold. This last argument does not apply above three.

Another sufficient case, even at three, is unramified line action and good reduction of $E$. Over a finite unramified splitting extension, all four abelian varieties then have good reduction and each arrow has kernel the appropriate direct sum of copies of the same finite flat $\lambda$-kernel, by diagonalizing the constant Eisenstein lattice inclusions. The two summands of $J/U$ are direct also over the integers there: the isogeny is killed on its kernel by $\lambda$ and the displayed basis change on the two copies of the kernel is invertible. They descend under unramified descent. The integral flat Kummer conditions are the full flat cohomology of the respective kernels, by vanishing of the first cohomology of the smooth abelian scheme over the local integers (Lang and Hensel). This gives the product assertion. For the two $H_D$ preimages, the scalar coefficient kernel maps to a line in the product kernel by an integral diagonal map after the unramified extension. The quotient extends as a finite flat kernel as well. Preimage of the flat cohomology is the scalar flat condition: the image of a flat class in the quotient which is generically zero is zero, by properness of a finite torsor, and a degree-zero correction also extends by properness. Both signs therefore give the same scalar condition. No corresponding assertion is established here when the line representation has wild inertia.
