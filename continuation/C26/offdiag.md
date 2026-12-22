# Off-diagonal primitives and the extra first Selmer class

This is the cohomological input to C10's companion calculation. Use C10/primary.md, C10/cross.md and the hypotheses of higher.md and transfer.md. We are in the remaining case where no active rational pole is $4,7\bmod9$. Active poles congruent to one modulo nine are allowed. Use the all-zero scalar choices of C10/lower.md at those poles. The first primary specialization is the one satisfying the extra condition of C10/cross.md.

Let $p_B,i_B$ be the primitive projection and inclusion of the exchanged pair, and let $Z_{B,j}$ be the length-$j$ Kummer of the actual pair points. On a successful length-$j$ specialization $X_j$ the ordinary opposite pair class
$$
           W_{j-1}=(p_B X_j-Z_{B,j})/\lambda
$$
is in its length-$j-1$ Selmer system, with compatible literal representatives in the notation of C10/lower.md. Write
$$
        W_1=e_- y+e_+ b,\qquad e_-=(1,1),\quad e_+=(1,-1).
$$
Here $b$ denotes the additive character called $d$ in C10/cross.md, not the coefficient of the elliptic equation. The opposite first module has signs $\sigma,1$ on these two vectors. The inclusion has $i_B e_-=-u$, $i_B e_+=2z_0=-z_0$, using the primitive normalizations of primary.md §1. In particular common sign choices on this basis affect the following comparisons only by the indicated common units. On a parameter family the same definitions give cocycles, with a Selmer assertion only at successful inputs.

## 1. Existence of both primitives

Use $\Psi$ from C10/cross.md, a cocycle of sign $\chi\sigma$ proportional to the shift $\psi$. There are cochains of signs $\chi$ and $\chi\sigma$, respectively, satisfying
$$
 \begin{aligned}
 C_y(gh)&=C_y(g)+\chi(g)C_y(h)+\Psi(g)\sigma(g)y(h),\\
 C_b(gh)&=C_b(g)+\chi\sigma(g)C_b(h)+\Psi(g)b(h).
 \end{aligned}                                                   \tag{1}
$$
In particular both restrict to additive characters on the line kernel. We first give the verification at the **constant input preceding** the C10/primary.md deformation, where the global cochain $X$ may still have errors at good split-line primes.

* Over three in the denominator case $\psi=0$ after splitting the signs, hence before by restriction and corestriction. Over the larger numerator auxiliary fields the same holds because the cyclotomic completion contains the ninth roots of unity. At the remaining numerator cyclotomic completion, $y=0$ by C10/lower.md §3. The two opposite elliptic conditions are the identical plane $L=\langle\psi,u_0\rangle$ of C10/wild.md §2. Hence $b\in L$, orthogonal to $\psi$ by local duality.
* At an active pole all prescribed readings of $y$ are zero by (5) of C10/lower.md and the hypothesis on the residue. The difference line $e_+b$ must be in the ordinary opposite pair condition since the marked local lift and actual points are Kummer. This means $b$ is in the intersection of the ramified line of $\alpha$ and the unramified line, hence zero. Even if the two signs use the reverse ordering the intersection is unchanged.
* At a good scalar ramification prime of the initial construction the line action splits over degree at most two. At the extra error primes of C10/primary.md it is already split. Both cups therefore vanish. At the other finite places away from three and the active poles, after splitting the signs the two elliptics have good reduction and the scalar is unramified. Both $y,b$ are unramified there. The original coefficient $P$ is a unit modulo cubes there by $q=(1+P)^2/P$, so $\psi$ is unramified too. The two cups vanish by the unramified calculation. These arguments descend by the prime-to-three degree of the change of signs.

These local statements show that both global cup obstructions vanish. For $\Psi\cup y$ this is the Brauer injection, and for $\Psi\cup b$ apply it after adjoining the ordering field and then descend. The large field of the initial tangent construction is totally imaginary. Thus we can choose both cochains at the constant input, with only finitely many places of ramification.

Here is the extension over the **entire primary parameter curve**, and then under the preparatory angular change at precision two. Use the two triangular coefficient modules with matrices
$$
       \begin{pmatrix}\chi&\Psi\sigma\\0&\sigma\end{pmatrix},
             \qquad
       \begin{pmatrix}\chi\sigma&\Psi\\0&1\end{pmatrix}.            \tag{2}
$$
A pair $(C_y,y)$ or $(C_b,b)$ is a genuine cocycle on its indicated module. By C10/cross.md (2), at primary level $y$ is constant and $b$ acquires one angular corestriction with a nonzero constant coefficient from the field fixed on the lines by $\langle r\rangle$, $r=(+,-)$. On that representative root field $\Psi$ is literally zero and $\chi=1$. Thus lift this angular corestriction through the second module in (2) by taking first coordinate zero over the root field and then corestricting. The resulting cochains obey (1). At the preparatory change of clean.md both $y,b$ acquire angular terms from fields containing $L$. For each of them one can again take first coordinate zero on the representative root field and corestrict in (2).

These choices are unramified off the scalar boundary. At infinity the sums of geometric residues on both triangular modules vanish: the complete Galois sums include a free central triple acting trivially on these modules, since $\Psi$ has zero central restriction. The normalizations at the base give precisely the old constant evaluations. On further reparameterizations take pullbacks, since angular changes at precision greater than two have no effect on $W_1$. When moving the base input to a new successful point, the evaluated constants change, but the inertia labels of these cochains persist unchanged on simple pullback.

The local conclusions about the two summands of $W_1$ hold also at all later successful specializations made by transfer.md. At the old places one takes arbitrarily close approximations to the previous base with the same first readings, and field restrictions. At any new place with scalar ramification both signs and the lines split, so the two ordinary pair conditions agree there. At the remaining new good places both are the unramified condition. Thus $e_-y$ and $e_+b$ separately lie in the opposite first pair Selmer. In particular $w=i_Be_-y$ is a first Selmer class on the original opposite module.

## 2. An explicit angular test for a companion

Suppose $n\ge4$ is even, and in the step from $n-1$ to $n$ we seek a companion $v\in\operatorname{Sel}(M\chi)$ with
$$
                               B(v,w)\ne0                        \tag{3}
$$
in the primary pairing on the original opposite Selmer. We will prescribe $v$ to have zero localization at all the old protected places. The test can be computed solely at the new transfer primes, provided the final specialization is made by transfer.md including the companion ray conditions below.

At the successful specialization the pair class $W_2$ is available from $X_3$, the reduction of $X_n$. Relative to a splitting through length two write its second coordinates as $a_-,a_+$ in the same ordered sum and difference axes. In the two-layer action the off-diagonal term from $e_-$ to bottom $e_+$ is $c\Psi\sigma$, and that from $e_+$ to bottom $e_-$ is $c\Psi$, for the same nonzero unit $c$. This follows from the two diagonal first digits $t+\alpha\pm\psi$ and the signed interchange, exactly as in C10/cross.md §1. Hence a global cohomological length-two lift of $e_-y$ is given by
$$
                       (e_-y,\ a_- - c C_b,\ c C_y).             \tag{4}
$$
Indeed subtracting the second cochain in (1) removes precisely the term involving $b$ from the first second-coordinate law, while the first cochain in (1) supplies the remaining off-diagonal term. This argument uses the common linear splitting modulo $\lambda^2=-3$, so there are no higher carries.

At a new transfer prime everything in the line field splits, and $\Psi=0$ there. The signed projection to the sum axis preserves local two-layer Kummers at such a place. In fact the two elliptic parameters differ by a cube, so after a local scalar isomorphism the product is two copies of the same elliptic curve. One can choose the isomorphism to match the two fixed generator bases through length two. Its leading unit and next digit can be adjusted by inversion and the deck automorphism, which generate all six units of $\mathbf F_3[\lambda]/\lambda^2$. The sum projection, with division by two interpreted at three, now comes from the ordinary product. Thus the lift using $(a_-,0)$ is locally Kummer. After applying $i_B$, the difference from (4), divided by $\lambda$, is up to a common unit the restriction to this split place of the vector
$$
                          \mathcal C=i_B(-C_b,C_y).             \tag{5}
$$
Over $L$ this is an additive vector character. Over all unprotected places other than the transfer primes, the classes in the pairing are unramified and Kummer or the companion vanishes. At each order-one designated prime the companion is made zero by its own ray condition. Consequently the pairing in (3) is the sum over transfer primes of the cups of (5) with the local companion. This uses a global cocycle lift (4) pushed forward, so that the global primitive in the obstruction pairing is zero.

Over the line field write the inertia coefficients of (5) as $c_i$, using uniformizer Kummer readings with the common chosen primitive root of unity. There is no claim that these coefficients descend as a linear tuple over the original field: the off-diagonal laws in (1) matter. At any one root define
$$
    R_{\mathcal C,a}=\left.(\mathcal C(t)-
                 (B+[T(t)/T(0)]\operatorname{id})c_a)
                                       \right|_{t=\theta_a}.    \tag{6}
$$
All terms are now over a root field containing $L$, and the singular term cancels. If $m$ is the companion inertia vector at a transfer prime near the selected root $a$, its Frobenius value is $(B+[T/T(0)])m$ on the local first Kummer graph. The cup of (5) with this companion is therefore, up to a common sign,
$$
                          \langle m,R_{\mathcal C,a}(F)\rangle.
$$
This is the same local computation as (4) of transfer.md. At the primary orbit before any preparatory change, the inertia of $C_y$ is zero while the inertia of $C_b$ at the label $g_i$ is a fixed nonzero multiple of $\chi(g_i)\Psi(g_i)$. To see this, the representative angular term has coefficient $(0,c_0)$ in the second module of (2), with $c_0\ne0$. Transport it by that triangular action and then multiply by $\chi(g_i)$ for the Kummer generator. This is the transformation used at the original row probe in C10's companion calculation.

## 3. Simultaneous transfer

At this parity the newest corrections for the length-$n$ problem also have sign $M\chi$. In transfer.md replace their module by
$$
                        (M\chi)\oplus(M\chi),
$$
the second copy being the global first class $v$ with initial value zero. The same columns, paired-prime construction, and self-adjoint-matrix surjectivity apply: the Hom to the Tate dual still vanishes by the individual Hom calculation. Include zero-column pairs with vectors spanning the two summands together. The unramified targets for the new component are exactly the first Kummer graph, without any initial regularized term. At old places the first correction pairs have second vector zero. Each further pair of opposite residue pairs uses the same old column, so its old local contribution vanishes in both components. Thus the companion is identically zero on the protected local groups. The final designated ray characters include its restrictions to each root field. Making these readings zero is exactly what ensures its local vanishing there.

The angular residuals of the two summands are tested independently since the two components of the residue vectors are arbitrary. A failure to impose (3) in addition to the ray conditions would therefore imply that for some ordinary equivariant tuple $\ell_i$ in $M\chi$, the difference
$$
                       R_{\mathcal C,a}-r_{\ell,a}
$$
is the restriction of a single additive vector character on $\Gamma_L$ at every root. This is the same annihilator argument as in transfer.md §4, applied to the extra linear functional and the second component only. It needs no equivariance of (5) beyond the line kernel. The comparison using the original row and the intervening angular probes is the separate task in C10's companion argument. If that comparison excludes this identity, both the desired pairing value and all the ray conditions can be attained together.

For clarity, the ordinary ray obstruction of the companion component is zero whenever its surviving tests are only the common characters of transfer.md. Indeed all extra changes in the second component use opposite residue pairs at identical old evaluations. Initially all nonzero fixed-error residues are in the first component. An auxiliary spanning pair with zero column can be taken at identity reference, so contributes zero to these common-character tests. No separate global pairing is needed to obtain this vanishing.
