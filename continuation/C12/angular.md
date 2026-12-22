# C12. Angular correction of all common-kernel tests in full rotation rank

This extends [quadratic.md](quadratic.md). Work over the initial positive field $K=k(\zeta)$ of [support.md](support.md), with the geometric Brauer–Manin hypotheses and signs used there and in [projected.md](projected.md). Use the rotation coordinates $b=b_0,\psi,\gamma$ and **assume them independent**. The mixed derivative is $D=\tau I+B$ in the orthogonal basis $e,r,t$ of [gluing.md](gluing.md), with $\beta=\operatorname{diag}(1,-1,1)$ and $B e=-b r-\gamma t$. All the entries of $B$ are fixed before the scalar choice. Use $s=\epsilon\delta$ for the sign of $t$, so the signs on $e,r,t$ are $-\epsilon,1,s$. The symbol $b$ here denotes an additive character, not the chart constant.

**Claim.** One can choose the initial seed so as to satisfy the elementary-quotient hypothesis (45) of [C25/direct.md](../C25/direct.md) for the hierarchy (51)–(52) of [hierarchy.md](hierarchy.md), without a condition on the lower block of $B$. This concerns the initial seed, not the global radical dimension. The correction uses the same charts, the probes of [C25/probes.md](../C25/probes.md), and a further split place with all three outputs of order one. The latter is chosen by its Frobenius in the mixed action through $\lambda^3$. It is separate from the place splitting in the entire fixed field required for (53).

## 1. Precisely the remaining tests

Let $W_0$ consist of $w\in P=\langle r,t\rangle$ of sign $-\epsilon$ such that $B w=0$ on the common kernel of $b,\psi,\gamma$. For $w\in W_0$ there are unique constant vectors $A,L,C\in M_W$ with
$$
                    B w=b A+\psi L+\gamma C .
$$
By self-adjointness $A_e=w_r,\ L_e=0,\ C_e=-w_t$. Put
$$
 \begin{split}
 X&=ce+\psi r,\qquad T_w=cw-\psi A-b L,\\
 E&=A_t+C_r,\qquad F=L_t,\qquad H=L_r .
 \end{split}                                                       \tag{62}
$$
The letters $E,F,H$ here denote scalar coefficients linear in $w$, separate from the output forms. Both $X,T_w$ are positive as residual-module classes by the signs in the derivative. In particular $(T_w)_e=-w_r\psi$.

At a good single-output scalar ramification of slope $a\in\{0,1,-1\}$, one has $X=aD e$ and
$$
                           T_w=aD w .                               \tag{63}
$$
Indeed $c=a\tau$, and $b=-a\psi,\gamma=0$ for nonzero $a$, while $b=\psi=0$ for $a=0$. These conditions include the split probes.

For completeness, every projected positive test using the elementary quotient in (52) is, modulo projected torsion and $\psi r,b r,\gamma t$, of the form $\operatorname{pr}_P T_w$. To see this apply the all-output probe in (53), write the test as $y+\tau u+cw$ with the entries of $y$ fixed before the seed, and subtract $\operatorname{pr}_P D u$. At the split probes with $v=0$, slope zero first forces the new $y$ to factor through $v=(b,\psi,\gamma)$. Indeed the projected Kummer graph has zero intersection with the unramified subspace there, and the prescribed readings span the whole kernel on the fixed additive quotient. Slope one then forces $B w=0$ on that kernel. Independence of the seed $c,\tau$ from the fixed characters follows by the two different inertia slopes, so $w$ has the specified sign. Subtract $\operatorname{pr}_P T_w$. The remaining test has only rotation coefficients. At a nonzero coordinate-axis probe its unramified reading must be a multiple of $\operatorname{pr}_P D e=-br-\gamma t$, by the projected local torsion graph. The first two axes force no $t$ entry there, and the third forces no $r$ entry. This proves the assertion, with the probe choices of [C25/direct.md](../C25/direct.md) §8.

We will kill the **formal trace** of $\operatorname{pr}_P T_w$ simultaneously for all $w$, using chosen coherent representatives (15). This means the expression [projected.md](projected.md) (31) computed with these representatives, even before requiring a projected Selmer condition. Only the value on a test in that Selmer space is intrinsically defined. The same choices give zero on $\gamma t$ by [projected.md](projected.md) §§3–4, hence also on $br$ by projected torsion. At an original old place use the geometric lift with the bottom correction by a multiple of $D e$. At good unramified places use unramified lifts. At ramified places with $\gamma\ne0$ use the zero common upper lift corrected by a multiple of $D e$, and elsewhere at ramified places use any allowed lift. These are the same choices as in [quadratic.md](quadratic.md) §5. The trace is linear with these fixed choices and vanishes on $\psi r$ and projected torsion by the actual primary pairing.

## 2. Sorting the differential

Use the standard inhomogeneous differential $d f(g,h)=f(h)-f(gh)+f(g)$ for scalar cochains, and write products of characters as cups unless specified otherwise. For a length-two cochain $N=X+\lambda Z$, the bottom differential is
$$
                       \Delta=d Z+D\cup X .
$$
For the global cochain in (31) this is $P$-valued. For a local actual lift it is zero. Thus we can contract against $T_w$ in place of its projection, both here and in the bottom differences of (31). We use a fixed splitting of the length-two coordinates throughout.

There is a scalar two-cochain $Q_w$ polynomial and homogeneous of degree three in the listed additive characters such that
$$
 \begin{split}
 d\big(\beta(Z\cup T_w)+Q_w\big)
   &=\beta(\Delta\cup T_w)+c\cup R_c+\tau\cup R_\tau+R_0,\\
 R_c&=\gamma\cup(E\psi+F b),\qquad R_\tau=-H\psi\cup b,\\
 R_0&=-(H B_{rr}+F B_{rt})\cup\psi\cup b .
 \end{split}                                                       \tag{64}
$$
Here $B_{rt}$ is the $r$-row, $t$-column entry. Indeed in the exterior algebra the term $-\beta((D\wedge X)\wedge T_w)$ is
$$
 c\wedge\gamma\wedge(E\psi+F b)
          -(H\tau+H B_{rr}+F B_{rt})\wedge\psi\wedge b .
$$
For example $D\wedge X$ has entries $\tau\wedge c+b\wedge\psi,\ -b\wedge c+(\tau+B_{rr})\wedge\psi,\ -\gamma\wedge c-B_{rt}\wedge\psi$. The terms in $\tau\wedge c\wedge\psi$ cancel. For the remaining terms use $w_rB_{rr}+w_tB_{rt}=bA_r+\psi H+\gamma C_r$. This gives the displayed exterior identity. Lift it on cochains by interchanging adjacent factors with the identity
$$
              x\cup y+y\cup x=-d\big(g\mapsto x(g)y(g)\big).
$$
Repeated factors use the same identity divided by two. This supplies $Q_w$ linearly in $w$, with every monomial containing a nonscalar fixed character from $B,b,\psi,\gamma$. In particular it vanishes on pairs of scalar inertia elements. These manipulations apply before any specialization of the additive characters.

Two related identities in cohomology will fix the old local phases:
$$
 \begin{split}
 \beta(X\cup T_w)&\equiv H\psi\cup b=-R_\tau,\\
 \beta(D e\cup T_w)-\beta(D w\cup X)&\equiv R_c .
 \end{split}                                                       \tag{65}
$$
For the first, the $c,\psi$ cross terms cancel by symmetry. For the second, the difference is $R_c+H(\psi\cup\psi-b\cup b)$ on cochains. The omitted squares are exact. Locally $\beta(D w\cup X)$ is exact by the existence of an actual lift and self-adjointness of $D$.


## 3. A primitive on the angular branches

Let the mixed representation over $K$ through $\lambda^3$ be $1+\lambda D_g+\lambda^2 J_g$, in the coordinates of [quadratic.md](quadratic.md) §2. Put
$$
             \theta(g)=\beta(J_g e,w)-\tfrac12\beta(D_g e,D_g w).
$$
This cochain is unchanged by scalar twisting, so it is fixed before any field choice in the support construction. It has positive conjugation sign as in that reference. It need not be additive. In fact, writing ${\rm Alt}(u\cup v)=(u\cup v-v\cup u)/2$, one has
$$
            d\theta={\rm Alt}\big(E b\cup\gamma+
                                   H b\cup\psi-F\gamma\cup\psi\big).
                                                                    \tag{66}
$$
Indeed $J_{gh}=J_g+J_h+D_gD_h$ gives the differential $(\beta(D_g e,D_h w)-\beta(D_h e,D_g w))/2$. The scalar terms cancel by symmetry, and (62) gives (66). In particular the values on commutators are the **negative** of the indicated alternating exterior form evaluated on $g,h$, with $x\wedge y$ evaluated as $x(g)y(h)-x(h)y(g)$.

Use the three output forms in [support.md](support.md) §1 over $K$. Group them by slope $a$, using $f_a$ here for the form with slope $a$. For each $a$ there is a factorization over its angular cubic field
$$
        f_a=d_a\prod_{i\in I_a}\ell_i,\qquad |I_a|=3,
        \qquad \lambda_a=b+a\psi .
$$
Here $d_a\in K^\times$ is fixed, the $\ell_i$ are conjugate forms, and $\lambda_a$ cuts out their field. For example in the first chart these are forms $q-\rho_i\bar q,\ s-\rho_i\bar s,\ s\bar q-\rho_i\bar s q$ respectively, with fixed angular cube roots $\rho_i$ for each group. In the second chart they are $q-\rho_i\bar s,\ \bar q-\rho_i s,\ N(q)-\rho_i N(s)$. This follows directly by taking differences of cubes. The group assignments follow from [C25/moving.md](../C25/moving.md) (31) or by the inertia test $b=-a\psi$ at a generic first or second boundary. For the third output the angular field is cut out by $b$. Choose indices $l_i\in\mathbf F_3$ with $l_{g i}=l_i+\lambda_a(g)$. Each such orbit has sum of indices zero.

For specialized inputs choose geometric cube roots $s_i^3=\ell_i$ and form the permutation cocycle
$$
          \zeta^{\xi_i(g)/\kappa}=g(s_{g^{-1}i})/s_i ,
$$
with $\kappa\in\mathbf F_3^\times$ orienting the scalar character. In particular, with $x_a=\sum_{i\in I_a}\xi_i$,
$$
                   \tau=\tau_*+\sum_a x_a,\qquad
                   c=c_*+\sum_a a x_a ,                            \tag{67}
$$
where $\tau_*,c_*$ are fixed characters from the untwisted scalar, the chart constants and $d_a$. This uses that the scalar exponents are all one modulo three and the elliptic exponents give the two nonzero slopes. Fixed rational cube factors can always be given their exhibited rational roots.

Define
$$
 m_a=
 \begin{cases}(E+aF)\gamma & a=\pm1,\\ -H\psi & a=0,\end{cases}
 \qquad
 \omega_i(g)=a^2\theta(g)+l_i m_a(g)+q_a(g)\quad(i\in I_a).
$$
There is a homogeneous quadratic polynomial $q_a$ in $b,\psi,\gamma$ making
$$
                 (d\omega)_i=aR_c+R_\tau                          \tag{68}
$$
in the permutation module. Indeed $d(l_i m_a)=-\lambda_a\cup m_a$ on each component. For $a=\pm1$ the exterior difference between $aR_c+R_\tau$ and (66) is $(E+aF)\gamma\wedge(b+a\psi)$, and for $a=0$ the right side of (68) is $-H\psi\cup b$. Thus the needed corrections are symmetric bilinear expressions, supplied by the same product identity as in §2. In particular $\sum_{i\in I_a}\omega_i=0$ on each orbit.

Choose a fixed global two-cochain $U_w$ over the initial positive field with
$$
                  dU_w=-(c_*\cup R_c+\tau_*\cup R_\tau+R_0).
$$
It exists by degree-three vanishing over the number field containing $\zeta$. All these choices may be made linearly in $w$, by choosing a basis. For the contracted permutation cup use
$$
       \langle\xi\cup\omega\rangle(g,h)
                    =\sum_{a,i\in I_a}\xi_i(g)\omega_{g^{-1}i}(h).
$$
Then
$$
 \mathcal F_w(Z)=\beta(Z\cup T_w)+Q_w+
                          \langle\xi\cup\omega\rangle+U_w,\qquad
                    d\mathcal F_w(Z)=\beta(\Delta\cup T_w).           \tag{69}
$$
Indeed the third term contributes $-\sum_a x_a\cup(aR_c+R_\tau)$, canceling the moving terms in (64). Use (69) with the global lift for the primitive of (31). Subtraction of the global-minus-local bottom cup then leaves the invariant sum of (69) on local lifts $Z_v$, up to the single overall trace sign. The old set includes every place of ramification of all fixed cochains and nonunit constants here.

## 4. Independence of old root choices

At a prescribed place use the actual local elliptic points with their first divisions chosen by the normalized roots of [relative.md](relative.md) §1. Use the $s_i$ in (67) to form the root of the plus $y$-coordinate and the scalar frame, incorporating the fixed factors with fixed roots and the rational cubes with their rational roots. Choose the minus root by (16) with its fixed phase. Thus replacing the tuple of local roots $s_i$ by other prolongations $\zeta^{p_i/\kappa}s_i$ has precisely the scalar and simultaneous elliptic discrepancies
$$
                  j_T=\sum_{a,i}p_i,\qquad j_c=\sum_{a,i}a p_i .
$$
For the elliptic assertion use $c=x_++b$, so the moving factors of $c$ are exactly those of $x_+$. A further choice of final division in the constant first kernel has no effect. Take the compatible mixed local lift adjusted as in [preserve.md](preserve.md) (57), with full bottom change $-j_T X+j_c D e$. It is still a local actual lift satisfying (15).

By (65) the change in the first term of (69) is $j_T R_\tau+j_c R_c$ up to a coboundary. The permutation cocycle changes by $dp$, giving
$$
        \langle dp\cup\omega\rangle
           \equiv-\langle p\cup d\omega\rangle
           =-j_T R_\tau-j_c R_c .
$$
All other terms of (69) are unchanged. Thus one can compute the local invariant using local root choices made **before** the global specialization. In particular its values are locally constant under the finite old approximations of [support.md](support.md) and their split copies, by continuity of the finite divisions and the near-one cube roots. This comparison does not require $T_w$ to be a local Kummer at an old place. The specified lifts rather than arbitrary representatives are used there.


## 5. Good single-output places

At a good place where all outputs are units in primitive input coordinates, every term of (69) is unramified with the unramified lift. Common rescaling of the inputs is harmless also at poles. On each angular orbit all the factors scale by the same power of the scalar, and one can use a common root of this power. The change of the contracted permutation cup is then zero by $\sum_{i\in I_a}\omega_i=0$. The scalar and first-label functions change by rational cubes, using their displayed roots. Root choices can also be changed by §4.

At a good fresh prime with a single nonunit output of order one or two use slope $a$. Here (63) holds, so any adjustment at the bottom by a local first Kummer has zero invariant cup with $T_w$. We may compute with the actual torsion lift $Z=aJ e$. All inactive angular factors are units in the unramified coefficient fields, hence their permutation cocycles are unramified. On the active orbit $m_a=0$ locally by the rotation conditions, so its term is $x_a\cup(a^2\theta+q_a)$. The cochain in parentheses is unramified since $\theta$ is twist-independent. Thus one may replace $x_a$ by $\tau$ here up to an unramified cochain, by (67). For $a=0$, both $b,\psi$ vanish so $q_0$ can be taken zero locally, by the quadratic correction of (68). The torsion terms vanish and all remaining terms are unramified.

Suppose $a\ne0$. Put $J'_g=J_g-D_g^2/2$. It is locally additive because the $D_g$ commute, being scalar plus a multiple of one unramified matrix. It is also unramified by scalar-twist invariance. In particular $\theta(g)=\beta(J'_g e,w)$ is locally additive. The first term of (69) becomes
$$
 \beta(J_g e,D_h w)
   =\tfrac12\beta(D_g^2 e,D_h w)+\theta(g)\tau(h)
                               +\beta(J'_g e,B_h w).
$$
The last term is unramified. The middle term and $\tau\cup\theta$ together are exact. Consequently modulo unramified cochains and coboundaries, (69) is the following homogeneous cubic polynomial in additive local readings:
$$
           R(g,h)=\tfrac12\beta(D_g^2 e,D_h w)+Q_w(g,h)
                                            +\tau(g)q_a(h).         \tag{70}
$$
Its differential is unramified since (69) is closed. Here is a check that this suffices even in the presence of possible cyclic cubic Bocksteins.

All the non-scalar readings in (70) are unramified characters, so factor through a single unramified $\mathbf F_3$ coordinate, denoted $z$ (adjoin such a coordinate if necessary). Together with the ramified $\tau$ they give a surjection onto the additive plane. The differential of (70) on this plane is a function of $z$ alone. Hence subtracting (70) evaluated with both $\tau$ coordinates set to zero gives an actual two-cocycle on the plane. It vanishes on the unramified-coordinate axis by construction and on the scalar axis by $w\perp e$ and the form of $Q_w,q_a$. Its commutator is biadditive, as for any central extension of an abelian group. Simultaneous negation preserves a biadditive form and negates this homogeneous cubic expression. Thus the commutator is zero. The resulting abelian extension splits on each axis and hence on their sum. The cocycle is therefore a coboundary. It follows that (69) differs from a coboundary by an unramified cocycle, proving zero invariant. In particular no unaccounted square or cyclic term survives at the singly ramified outputs.

## 6. The additional correction at full rotation image

Let $W_1$ be the subspace where $E=F=H=0$. Then $L=0$ since $L_e=0$, and the operator
$$
                  \mathcal L e=w,\qquad
                  \mathcal L r=-A,\qquad\mathcal L t=-C
$$
is self-adjoint by $A_e=w_r,\ C_e=-w_t,\ A_t+C_r=0$. It commutes with the signs by the transformation of the first digit, and $\mathcal L D e=D w$ by construction. Thus $T_w=\mathcal L X$, and [quadratic.md](quadratic.md) §§1–5 apply to this entire subspace, including the stated formal-trace combination rule. First perform those finite geometric and correction-place choices. Include all the split probes for §1 and [hierarchy.md](hierarchy.md), using a separate split all-output prime as required there. Single-output probes cost zero by §5, and the separate all-output prime may be taken split in the mixed action through $\lambda^3$. The finitely many fixed cochain data of the present proof were included in the initial old set, before the geometric choices.

By (69) and §§4–5 the formal traces on $W_0$ are determined by a fixed linear functional on $W_0$ from the prescribed places, multiplied by the final specialization degree. All other places contribute zero. One can compute this functional before making the affine line and choosing the final extension, on the two direction fields already realized over the preliminary field. The functional vanishes on $W_1$, by the preceding application of [quadratic.md](quadratic.md). Equivalently, apply the construction once with no further correction and use that the specialization degree is prime to three. Different global primitives require no comparison at individual places, since their difference is a global scalar two-cocycle of total invariant zero.

At one additional large good prime split in the quadratic coefficient field take the chosen Frobenius to be a commutator of two positive elements in the fixed finite group of the untwisted mixed action through $\lambda^3$, the rotations and any additional fixed elementary data. More than one such prime may be used. Thus $b,\psi,\gamma$ and all other fixed additive characters vanish locally. Make all three outputs have order one at once by the common-output construction in [hierarchy.md](hierarchy.md) §1. This is possible since the chart constants can be included in the elementary data. The scalar $T$ of the chart has order zero in (3) and order three in (4), with unit $l$, and $c$ is unramified. Consequently all terms of (69) except the angular one are unramified for the local unramified lift. On the two nonzero-slope orbits $\omega_i=\theta$, and on the zero-slope orbit it vanishes. At the selected component the invariant contribution up to the common unit of the convention is
$$
                            2\kappa\,\theta(\mathrm{Fr}).
$$
Indeed the two active orbit products have order one each. The conjugate component contributes the same value, since $\theta$ is positive and both products have order one there too. In the negative chart the two first outputs interchange, preserving the sum. Thus the total is $4\kappa\,\theta(\mathrm{Fr})$, a nonzero unit times the reading. There is no change to any rotation Artin sum of [support.md](support.md) §3.

By (66) and full rotation image these readings span the three coefficient functionals $E,F,H$ on $W_0$. Explicitly choose the two elements with readings the $b,\gamma$ axes, the $\gamma,\psi$ axes, or the $b,\psi$ axes. Reversing the order reverses the reading. These evaluations are realized by Chebotarev with a selected component, in fields fixed before the affine line. Their span is exactly the annihilator of $W_1$, so they cancel the previously determined functional on all of $W_0$ simultaneously. They do not disturb the correction on $W_1$. All these places are prescribed old places in the one affine specialization. This proves the claim of §1.

The result controls (45) for the specified hierarchy. It does not assert (45) for arbitrary further extensions enlarging the elementary quotient, nor does it bound the final primary radical. The secondary correction (47) of [C25/direct.md](../C25/direct.md) remains a separate issue for applying that construction.


## 7. Finite checks and use with the defect construction

The accompanying [angular_test.py](angular_test.py) checks (64) by reconstructing the full trilinear tensor from the adjacent-interchange correction, and (65), (66), (68) by bilinear identities. It uses a determining set of 55 inputs for polynomials of degree at most two in the nine entries of the three lower blocks for $b,\psi,\gamma$, on each of two basis directions $w$. It then reconstructs the split-axis coboundary for (70) on every pair of the local additive plane, totaling 26,730 local checks over three slopes. Separate tests cover 765 and 778 nondegenerate angular-root calculations for the two chart signs in [hierarchy.md](hierarchy.md), and 729 pairs of permutation-cochain and local-frame calculations in [preserve.md](preserve.md). These tests concern the finite identities, not the geometric or arithmetic existence inputs.

Together with [C25/secondary.md](../C25/secondary.md), the additional scalar condition of [C25/direct.md](../C25/direct.md) can also be addressed for full rotations. The two further preparatory primes there lie on a new marked family after the seed of this note, and their opposite primitive readings preserve (45) on the rebuilt hierarchy. The conclusion of those arguments is an everywhere locally admissible global mixed **Selmer** cocycle of length two with exact $p$-comparison. This does not force the actual global Kummer condition of [gluing.md](gluing.md) (13).
