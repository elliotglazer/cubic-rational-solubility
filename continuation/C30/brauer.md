# The matching primary test is a Brauer evaluation on the original surface

C30. This supplements C21 `primary.md`, using the same $H,G=H-1,D,\delta$ and pencil notation. The identification below needs no Tate–Shafarevich finiteness and no Schinzel hypothesis. It uses the elementary local Kummer orthogonality of the multiplication-by-three pairing. It supplies **only** the finite initial test in that note, not either subsequent switch.

## Statement

Let $K=\mathbf Q(\zeta_3,\sqrt\delta)$, with order-three characters $w,b=b_H$ on $G_K$ independent as in C21. Write $L_D,L_H$ for their cyclic cubic fields over $K$. Write $H(s)=p\prod(s-r_i)$, numbering the roots so $g r_i=r_{i+b_g}$. Assume $p=N_{L_H/K}d$, exactly the norm condition obtained in C21 from the branch in which every old locally soluble section admits $b$. Write $d_i$ for the translates in the same order as the roots.

In the pencil of $X$, put $s=S/T$, and write its three split norm coordinates as $X_i$ with $gX_i=X_{i+w_g}$, using the sign convention $\sum X_i=3T$. If the original trace variable has the opposite sign, negate the norm coordinate accordingly. On $T\ne0$, put
$$
 x_i=X_i/T,\qquad u_i=d_i(s-r_i),\qquad
 \prod x_i=\prod u_i=a=H(s),\qquad \sum x_i=3.
$$
These are rational functions over the corresponding constant extensions. On any local point with $a\ne0,1$, take the radical lift $F(b;u)$ of C21 `primary.md` and the local comparison used there. Then the local summand of $B(b,w)$ equals, up to a single fixed nonzero scalar in $\mathbf F_3$, evaluation of the following class of $\operatorname{Br}X_K$.

Write $\sigma,\tau$ for the generators of $\operatorname{Gal}(L_D L_H/K)$ shifting only $x_i$ or only $u_i$, respectively, by $+1$. Use the crossed product with operators $\mathcal S,\mathcal T$ implementing $\sigma,\tau$ on coefficients and relations
$$
          \mathcal S^3=u_2/u_1,\qquad
          \mathcal T^3=x_2/x_1,\qquad
          \mathcal T\mathcal S=(x_2/u_2)\mathcal S\mathcal T .             \tag{1}
$$
In particular a Brauer–Manin orthogonal adelic family for the **original surface** gives old choices passing the zero test of C21, under its stated conditions on the omitted places. The family restricts to $K$, with orthogonality by corestriction, or one may use the corestriction of (1) over $\mathbf Q$. The choices can be made on the required open by local density and local constancy.

## 1. The crossed product is unramified

The compatibility relations for $c=x_2/u_2$ are
$$
 N_\sigma c=\tau(u_2/u_1)/(u_2/u_1),\qquad
 N_\tau c=(x_2/x_1)/\sigma(x_2/x_1).
$$
They follow from the two equal products, so (1) defines a crossed product. Its coefficients are ratios of linear forms $X_i,d_j(S-r_jT)$. Away from their divisors it is an étale crossed-product algebra. Their vanishing on $X$ cuts out exactly the nine lines
$$
                         X_i=0,\qquad S-r_jT=0.
$$
Each line has trivial stabilizer in the constant group, by independence of the two cycles. In particular the reduction over the generic point of any such divisor already splits both fields. This proves vanishing of the residues, including at $T=0$ where the ratios have no generic pole or zero.

Equivalently one can extend the algebra directly. In the split surface the divisor of its factor set is a 2-cocycle in the free permutation module on the nine lines, whose positive group cohomology vanishes by the trivial stabilizers. Write the divisor as $D_g+gD_h-D_{gh}$, with $D_g$ supported on the grid. Use the summands $\mathcal O(D_g)[g]$ in the crossed product over the split constant field. Multiplication by the factor set gives isomorphisms $\mathcal O(D_g)\otimes g\mathcal O(D_h)\to\mathcal O(D_{gh})$ with the standard convention $\operatorname{div}(f)+D\ge0$ for sections. The resulting algebra on the base is Azumaya, since after splitting the finite étale constant cover and locally trivializing the line bundles its fibres are the full matrix algebras of the simply transitive groupoid, with all multiplication factors invertible. This construction agrees with (1) off the grid.

## 2. The other radical lift is an actual local Kummer

Over a completion of $K$, let $E'=E_{1-a}$ in the Fourier coordinates of C21 `exceptional.md`, so
$$
                X^3+Y^3+a Z^3=3XYZ .
$$
Use homogeneous coordinates $[X:Y:M Z]$ for the next calculation, with $M^3=a$. The origin is $[1:-1:0]$, $Q'$ acts by $[A:B:C]\mapsto[\zeta^{-1}A:\zeta B:C]$, and $R=R(M)$ is $[0:-1:1]$. Thus $gR=R+q_gQ'$ when $gM=\zeta^{q_g}M$. The left cyclic shift $[A:B:C]\mapsto[B:C:A]$ acts as translation by $-R$: it has no fixed point on this smooth cubic because an eigenvector would require $M^3=1$, and its square sends the origin to $R$. A fixed-point-free automorphism of an elliptic curve is a nonzero translation, since subtracting a nonidentity linear automorphism from the identity is surjective.

Choose $Y_i^3=x_i,\ \prod Y_i=M$ recursively in the algebraic closure, so
$$
 gY_i=\zeta^{f_{g,i}}Y_{i+w_g},\qquad
 q_g=\sum_i f_{g,i},\qquad r_g^*=\sum_i i f_{g,i}.
$$
The star distinguishes the weighted exponent from a root of $H$. Let $P=[Y_0:Y_1:Y_2]$ in the coordinates $[X:Y:MZ]$. The two identities on the $x_i$ put $P$ on $E'$. In the same fixed coordinates $gP$ is obtained by shifting the tuple left by $w_g$ and applying exponents $f_{g,0},f_{g,1},f_{g,2}-q_g$. Their sum is zero, so projectively this is $Q'$ to the power $f_{g,1}-f_{g,2}+q_g=r_g^*+q_g$. Hence
$$
                   gP-P=-w_gR+(r_g^*+q_g)Q'.
$$
It follows that
$$
                F(w;x)_g=w_gR-r_g^*Q'=g(R-P)-(R-P)
$$
is literally a multiplication-by-three boundary, since its values are killed by three. Its image in the quotient by $\langle Q'\rangle$ is $w$. This uses the actual local point on $X$ and no global choice of an elliptic point.

## 3. An explicit cup calculation

Choose likewise $U_i^3=u_i,\ \prod U_i=M$, with exponents $e_{g,i}$ and $p_g^*=\sum i e_{g,i}$. The C21 lift is $F(b;u)_g=b_gR-p_g^*Q'$. Both sums of unweighted exponents are $q_g$. In particular
$$
              r^*_{gh}=r_g^*+r_h^*-w_h q_g,
              \qquad p^*_{gh}=p_g^*+p_h^*-b_h q_g .
$$
Use the alternating pairing on $(R,Q')$ with value $\zeta$ on that ordered pair. This is the Weil pairing up to one fixed sign. Indeed the true value is primitive and constant on the connected parameter open with chosen $M$, and changing the cube root adds a multiple of $Q'$ to $R$. The exponent of the cup $F(b;u)\cup F(w;x)$ is
$$
                -b_g r_h^*+b_g w_h q_g+p_g^*w_h .
$$
Subtract the coboundary of $b_g r_g^*$. Its exponent becomes
$$
                C(g,h)=r_g^* b_h+p_g^* w_h-q_g b_h w_h .                 \tag{2}
$$
To identify its crossed product, put $L_x=Y_1/Y_2,\ L_u=U_1/U_2$, and
$$
       A_x(0)=1,\quad A_x(1)=x_2/M,\quad A_x(2)=M/x_1
$$
with analogous $A_u$. Direct division gives
$gL_x/L_x=\zeta^{r_g^*}A_x(w_g)$ and $gL_u/L_u=\zeta^{p_g^*}A_u(b_g)$.
Use representatives $0,1,2$ of $w_g,b_g$ as integers in exponents. Take the multiplicative 1-cochain
$$
                Z_g=L_x^{b_g}L_u^{w_g}M^{-b_gw_g}.
$$
Write $k_b=(b_g+b_h-b_{gh})/3$, $k_w=(w_g+w_h-w_{gh})/3$, and $\Delta(bw)=b_gw_g+b_hw_h-b_{gh}w_{gh}$. Then
$$
 \frac{\zeta^{C(g,h)}}{(dZ)(g,h)}
  = A_x(w_g)^{-b_h}A_u(b_g)^{-w_h}
       (x_2/x_1)^{k_b}(u_2/u_1)^{k_w}M^{\Delta(bw)}.                    \tag{3}
$$
The total exponent of $M$ is divisible by three, so the right side uses only the two constant cyclic fields and the original parameter. It depends on $g,h$ through $(w,b)$. On the $\sigma$-subgroup its cyclic parameter is $u_2/u_1$, on the $\tau$-subgroup it is $x_2/x_1$. The values at $(\tau,\sigma)$ and $(\sigma,\tau)$ are $1/u_2$ and $1/x_2$. This proves (1) for the cup. The same formulas specialize at local places even if the local image of $(w,b)$ is proper, by pulling back the factor set.

Finally $F(b;u)$ differs from a local multiplication-by-three boundary by the inclusion of $d_v$ on $Q'$, using the choices of C21. In the cup its boundary term vanishes by local Kummer orthogonality since $F(w;x)$ is itself such a boundary. The remaining cup is exactly $d_v\cup w_v$ up to the fixed sign. This proves the local equality and the initial-test assertion by summing. In the absence of a single global parameter $s$, equation (3) still computes the contribution at **each** independently chosen old place, since the $u_i$ use the same fixed norm element throughout. The zero contributions off the old set are those in C21 `primary.md`. In particular if $H(s)$ vanishes at a good place modulo the maximal ideal, local solubility forces $w=0$ when the valuation is one. For larger valuations the local primary Kummer at such a place is zero by the triangle calculation in C21 `result.md`, so again $w=0$. At good or nodal places all remaining terms are unramified by the local calculations there.

## 4. Passing orthogonality through a quadratic identification

Suppose two smooth cubic surfaces $X,X_0$ over $\mathbf Q$ are isomorphic over a quadratic field $E$. Then Brauer–Manin nonemptiness is equivalent. One direction suffices by symmetry. Restrict an orthogonal family of $X$ to $E$ and transport it to $X_0$. This gives orthogonality over $E$ by corestriction. For a finite list of Brauer classes on $X_0$, use local density to choose the two local conjugate points in general position over each rational place, preserving all evaluations of the restricted list. At a split place the two points can be chosen independently. At a field place this is density on the Weil restriction, geometrically the product of the two surfaces. Thus their joining line cuts a third rational point $Q_v$. The sum of the degree-two cycle of the pair and $Q_v$ is rationally equivalent to a fixed rational line section of $X_0$, by the intersection product of two hyperplanes. For any member of the list, evaluation at the pair summed over all rational places is zero by the orthogonality over $E$, and evaluation of the fixed line section sums to zero by reciprocity. Evaluation of a Brauer class factors through zero-cycles modulo rational equivalence on a smooth projective variety. Hence the points $Q_v$ are orthogonal to the list. Take the list modulo constants, or apply compactness to the finite intersection property. Ordinary existence of a rational point also transfers by a quadratic secant.

## 5. Conditional application to both radical Hesse signs

These are applications of **the proposed implications of C21**, retaining their hypotheses. In particular they introduce ordinary Schinzel assumptions that are not part of the elementary Brauer identification.

Use the Hesse identification of `negative:hesse` outside its finite geometric exceptions, with nonzero independent positive rotation radicals. In the coordinates of `negativeinterface.tex`, “Generic lines”, take $M=(a^2-9)/2$, $G(z,T)=U^3-h_0V^3$, $H=G+T^3$. Here $h_0=(a^2-9)/(a^2+27)$, and the formulas for $U,V$ are rational since $a^2\in\mathbf Q$. In particular $G$ has discriminant sign $\chi$ and its splitting radical over $E$ is $h_0$. The coefficient $D=2a(a^2+27)$ is a rational cube class over $E$ in both cases. For $a=3\lambda m$, the rational representative is $2m(m^2-1)$ by `negative:interface`. After rescaling, the rational coefficient model has the same $E$-isomorphism class as the original surface, hence may be used by §4. With $\pi^3=D$, the three forms $\zeta^i\pi x+\zeta^{-i}\pi^2 y-T$ realize exactly the cubic norm presentation with pure cubic field $\mathbf Q(\pi)$, of sign $\delta_D=\chi$. The identity is
$$
 \prod_i(\zeta^i\pi x+\zeta^{-i}\pi^2 y-T)
                  =D x^3+D^2 y^3+3D Txy-T^3.
$$
As in C17 §4, a zero leading coefficient or a rational root of $G$ gives a point. Otherwise use affine normalization $H(s)=p s^3+s+r$ after depression; any vanishing of the resulting linear coefficient can be omitted here as an exceptional parameter, or treated as geometric cyclicity. The discriminant sign of $H$ is the square class of $a^2$ by `negativehesse.tex`. The splitting radical of $H$ over $E$ is $v=(a+3\lambda)/(a-3\lambda)$ up to inversion, and $J=H+\operatorname{disc}(H)/(27p^2)$ has the same cubic splitting field over $E$, by the generic-lines Cardano calculation. The $J$-formula is unchanged under common affine reparametrization, as the discriminant and squared leading coefficient have the same transformation.

* If $a\in\mathbf Q$, then $h_H=1,\ g_G=\chi,\ \delta_D=\chi$. The two sign inequalities of C21 `result.md` hold. Subject to its working proof, (E) over $\mathbf Q$ and ordinary Schinzel for pairs of irreducible cubics, local solubility suffices. This includes the wild additive case.
* If $a=3\lambda m,\ m\in\mathbf Q$, then $h_H=g_G=\delta_D=\chi$, in particular $g_G\ne\chi\delta_D$. The characters $w,b_H,b_G$ are independent over $E$ by `negative:interface` outside its finite geometric exceptions. Since $b_J$ is a nonzero multiple of $b_H$ there, a prime splitting $D,G,E$ with $J$ irreducible is available by Chebotarev. No extra dual detector is needed. Thus C21 `primary.md` and `normic.md` apply, with the initial test above. Retain (E) and ordinary Schinzel for the prescribed pairs of degrees three and nine. The NP input of the first version can be removed by C30 `late.md`. If some locally soluble section excludes $b_H$, use its alternate branch through C21 `exceptional.md`.

These implications do not dispose of the omitted geometric exceptions, and do not give a Schinzel-free arithmetic argument for either sign.

**Tests.** `check_brauer.py` and `check_brauer.log` check the two modular exponents, the cyclic signs on the Fourier coordinates, and the Laurent factor set of (3), including the cocycle identity on every triple of the nine-element group. These are finite identity checks, independent of both the construction of the auxiliary primes and arithmetic duality.
