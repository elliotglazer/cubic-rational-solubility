# Cyclic cubic surfaces in an oriented Hesse frame

Geometric and arithmetic reduction, 21 December 2026. Applies to **arbitrary** cyclic $X$, including those whose branch plane cubic does not have $j=0$. It extends the geometric integral square of [cyclic-polarization.md](cyclic-polarization.md). For the full cyclic permutation and independent rotations, it extends the elliptic inputs of [trace-elliptic.md](trace-elliptic.md) to the same generality. The non-Galois cubic splitting pattern and smaller rotation groups still require their own arithmetic.

## 1. A frame of degree prime to three

Let $X$ be smooth with equation $T^3+G(x_0,x_1,x_2)=0$, and suppose $k$ is a number field without $\mu_3$. The plane cubic $C_0:G=0$ is smooth. Choose a cyclic subgroup $H$ of the three-torsion of its Jacobian $J_0$. Geometrically there are four choices. Pass to a field of definition of a choice in an orbit of size prime to three. To retain the nontrivial cyclotomic sign $\chi$, one can argue in the joint Galois group as in [Weyl-prime-to-three.md](Weyl-prime-to-three.md) §3. A Sylow three-subgroup has a unique stable line if it acts nontrivially on $J_0[3]$, so its sign-negative normalizer also preserves that line.

There is a caveat if the Sylow subgroup acts trivially on $J_0[3]$. An element of a 2-group in $\mathrm{GL}_2(\mathbf F_3)$ of determinant minus one need not preserve a line. In this case one may need to pass to a field containing $\mu_3$ to get this marking. The purely geometric construction and normal form over the field of definition still hold. The oriented arithmetic application below assumes a marking with $\chi$ nontrivial. In particular the caveat does not affect the case of full Sylow image on the lines of $X$: if $J_0[3]$ has trivial Sylow action, the Sylow group on the flexes acts by translations only, of order at most nine. Its kernel on flexes has order at most three since fixing all nine points fixes the base plane projectively and only the common cubic rotation of $T$ remains. Indeed all 27 lines project to flex tangents and an element fixing the flexes fixes the induced projective structure on their configuration; the common-rotation assertion also follows directly from the coordinate formulas below by putting all flex shifts zero. This bounds that Sylow group by 27.

Over an algebraic closure let $h\ne0$ generate $H$. Translation by $h$ preserves the degree-three embedding line bundle, hence acts projectively on its complete linear system. Its eigenvalues on the plane are distinct, since a line of fixed points would meet $C_0$. The three eigenpoints are off $C_0$ as well. Normalize the eigen-coordinates $x_i$, indexed modulo three, and scale them so that
$$
       T^3+x_0^3+x_1^3+x_2^3-3\delta x_0x_1x_2=0.
$$
Indeed all pure cube coefficients are nonzero, forcing invariance of the ternary polynomial under $\operatorname{diag}(1,\zeta,\zeta^2)$ and leaving only the indicated mixed monomial. Smoothness means $\delta^3\ne1$. Put $X_i=x_i/(1-\delta^3)^{-1/3}$ using the same root in all three positions. In these coordinates the equation is
$$
 (1-\delta^3)T^3+\sum X_i^3-3\delta X_0X_1X_2=0 .                         \tag{1}
$$
The flexes are
$$
 Q_{i\ell}:\quad X_i=0,\quad X_{i+1}+\zeta^\ell X_{i+2}=0.
$$
Their tangent lines have equations
$$
 X_{i+1}+\zeta^\ell X_{i+2}+\delta\zeta^{2\ell}X_i=0 .                   \tag{2}
$$
Direct substitution reduces the ternary form to $(1-\delta^3)X_i^3$. These indeed give the nine flexes, and all 27 surface lines $L_{i\ell v}$ are given by (2) together with
$$
 X_i+\zeta^v T=0 .
$$

Let $s$ be a Galois element. Since it preserves $H$, it permutes the three axes, inducing a permutation $p$ of the indices. Write $p(i)=a i+b$ with $a=\operatorname{sgn}(p)$. The equation above or the triples of tritangent planes $X_i+\zeta^v T=0$ show that
$$
       sX_i=\zeta^{d_i} X_{p(i)},\qquad s\delta=\zeta^{-\sum d_i}\delta .
$$
Here the $X_i$ are **linear forms** and $T$ is fixed. In particular $\delta^3\in k$. Direct application to the defining equations gives
$$
 s(L_{i\ell v})=L_{p(i),\,a\chi\ell+t_i,\,\chi v-d_i},
 \qquad t_i=a(d_{i+2}-d_{i+1}).
$$
The action on $H$ therefore has character $a\chi$, and on $J_0[3]/H$ it has character $a$. The full line group lies in this monomial extension of the permutation group. The equations also show why the common rotation is the entire kernel fixing the flex labels when $\chi=+1$.

Writing $L$ for the étale cubic algebra of the three axes, choose linear coordinates $Y_i$ conjugate under pure permutation with $X_i=\alpha_iY_i$, $\alpha_i^3=A_i$. This is possible by taking a linear form spanning the axis coordinate line over its field of definition. Then $A=(A_i)\in L^\times$ and $R=-3\delta\prod\alpha_i\in k$. Equation (1) descends as
$$
 \left(1+\frac{R^3}{27\,\operatorname N A}\right)T^3+
       \operatorname{Tr}_{L/k}(A Y^3)+R\,\operatorname N_{L/k}(Y)=0.
$$
There is no assertion that the norm term can be discarded. Its coefficient may be nonzero even in the full Sylow situation.

## 2. The exact incidence lattice and the permutation sign

On the marked equianharmonic section write $f_{i\ell}$ for the evaluation at $L_{i\ell0}$ minus a fixed binary flex $O$. The line with last index $v$ evaluates to $\rho^{-v} f_{i\ell}$, where $\rho$ corresponds to multiplying $T$ by $\zeta$. All tritangent relations of trace-elliptic §2 still hold. In particular the three lines with indices $(i,u,-v)$, $(i+1,v,u)$, $(i+2,-u-v,0)$ meet pairwise by substitution in (2). For example at the intersection of the first two one has $X_i=-\zeta^{-v}T$, $X_{i+1}=-\zeta^u T$, $X_{i+2}=(1+\delta\zeta^{u-v})T$. Three pairwise intersecting lines on a smooth surface are coplanar, using the tangent plane if concurrent. The fixed-$i$, fixed-$v$ triples are directly coplanar.

Put $D_i=f_{i1}-\rho f_{i0}$. The same identities give $D_i-D_{i-1}=-\lambda f_{i0}$. For $h=\pm1$ one has
$$
 f_{i,\ell+h}-\rho^h f_{i\ell}=h\rho^{-\ell}D_i,\qquad
 f_{i,\ell-h}-\rho^h f_{i\ell}=-h\rho^\ell D_{i-1}.
$$
The second formula follows from the first, the relation for $\lambda f_{i0}$ and $1+\rho+\rho^2=0$, or by the three possible $\ell$. The binary-origin contribution cancels in $D_i$ since $\rho$ fixes each binary flex. Consequently
$$
 sD_i=\chi a\,\rho^{d_i+d_{i+1}-d_{i+2}}\ D_{\,p(i)+(a-1)/2}.           \tag{3}
$$
The permutation in (3) is the induced permutation on the three unordered pairs of consecutive indices. It is identified with the original permutation by indexing each pair by its omitted index.

Thus the abelian variety $\mathcal T$ of cyclic-polarization §1 uses the additional sign $a$ on its common semilinear action, namely $\mathcal T$ is obtained from the companion by the signed permutation and inverse rotations of (3), without the outer $\chi$. Both $N$ and $N^\vee$ are stable, and all the integral incidence calculations of that note apply. There are two checks needed beyond the transformation formula.

1. In the two tangent characters of cyclic-polarization §2 the differences of the three indicated flexes still span $J_0[3]$. Two flexes on one axis differ by its subgroup $H$, and a third off that axis gives another independent direction.
2. To prove orthogonality in cyclic-polarization §3, independent scaling of the three axes is unnecessary. The subgroup $\sum d_i=0$ preserves (1) for every $\delta$. The three characters $d_i+d_{i+1}-d_{i+2}$ remain distinct on this subgroup, since their pairwise differences are not multiples of $(1,1,1)$. Thus the same diagonal pairing and hence the same scalar $6(m-b)$ follow.

All local generation, arithmetic residual and monodromy statements in cyclic-polarization which use only the integral square therefore remain available, with the indicated signed action. In particular the geometric exact sequence for the fixed $\lambda$-kernel has the same form as in cyclic-lower. Its one-dimensional top quotient is still $\epsilon$, the companion sign. Indeed the augmentation plane modulo its diagonal has permutation sign $a$, canceled by the extra factor $a$ in $\mathcal T$.

## 3. Full rotations with cyclic permutation

Suppose $a=1$, $L/k$ is a cyclic cubic field and the three Kummer coordinates over $L(\zeta)$ are independent. Then (3) is precisely the formula of trace-elliptic §2. The auxiliary local conditions in §1 of that note, including its local exclusion, have the following realization for the general norm term.

Choose a sufficiently large good prime splitting on $L$ and $\chi$ with $(d_0,d_1,d_2)=(1,1,0)$ by Chebotarev. The three flexes $Q_{2,\ell}$ and their corresponding individual surface lines are all defined over the local field, as is immediate from (2) and the Galois formula. The base flex tangent cuts $X$ in three rational lines, so the companion has a smooth local point persisting for every sufficiently close line. More precisely at this prime with good integral data it has a smooth residue point away from the concurrence, so equality of the reduction of the selected line to this tangent suffices by Hensel.

Move the base line from the tangent by one uniformizer in a direction not keeping the chosen flex. In a local coordinate $z$ on the line vanishing at the flex, the binary restriction is a unit times $z^3$ modulo the prime. The perturbation makes the constant coefficient have valuation one, by smoothness at the flex. The cubic is Eisenstein, and its discriminant is $-27$ times a nonzero square up to a principal unit, by the valuation of the constant term. Thus its sign is split and its three roots form a ramified cyclic cubic extension. To see also the nontrivial cubic inertia in the companion twist, diagonalize the binary form over the local field. One can first make its leading coefficient one up to a unit and remove its quadratic term, obtaining $z^3+pz+q$ with $\operatorname{ord}p\ge1$, $\operatorname{ord}q=1$. Its Hessian has two distinct roots over the local field, one limiting to each of two distinct residue directions after dividing the Hessian by the uniformizer. Indeed up to a unit the Hessian of $x^3+pxy^2+qy^3$ is $3p x^2+9q xy-p^2 y^2$. Its reduction after division has a simple root $x=0$ and a distinct other root. The two root directions furnish an invertible integral diagonalization; the two values have orders one and zero. The companion is therefore a ramified cubic twist of one of good reduction.

The three exponents $d_i+d_{i+1}-d_{i+2}$ are $(2,0,0)$. As in trace-elliptic §2 the three marked Kummer lines on the $L$ side are ramified with slopes not all equal. In particular the restriction of the binary-root class cannot be a primary class over $L$. The lines, smooth local points, old local sections and Hilbert choices of that note remain compatible: only the prescribed neighborhood at this one place has changed. All further arguments in trace-elliptic use the tritangent identities, the relative rotations and the companion field rather than a diagonal equation for the branch curve. Under their stated hypotheses the same conclusions thus hold for (1). This extends the elliptic step only, not the full Prym argument.

## 4. A distinct case when the permutation sign equals the cyclotomic sign

When $a=\chi\ne1$ and the three slots form one orbit, $L/k$ is a non-Galois cubic with quadratic resolvent $k(\zeta)$. Its normal closure is denoted $M$. The elliptic factor in $\mathcal T$ now has primary $\lambda$ character $\epsilon\chi$ over $L$, whereas the companion has $\epsilon$ over $k$. The marked class $\gamma$ on the $L$ factor still has translates over $M$ differing by the restriction of the binary class, by the identity $D_i-D_{i-1}=-\lambda f_{i0}$ there. This does not identify the two primary scalar characters over $k$.

There is a genuine difference for simple Euler balancing. At any new good prime away from three ramified in the twist and inert on $\chi$, the factorization in $L$ has degrees one and two. The degree-two place has split cyclotomic character and no change of primary-minus-dual dimension. The degree-one place has the sign opposite to the companion. Thus the two Euler differences change by $(1,-1)$ or $(-1,1)$. At a prime split on $\chi$ neither changes. Consequently their sum is invariant under these new-prime changes. A construction imposing both Euler differences equal to one must justify that initial sum, or use another method. No such equality is assumed here.
