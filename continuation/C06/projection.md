# C06 Y. The branch when the two CM scalar conditions agree

This is a global linear-algebra consequence of C07/result.md §§2,4.1 and C08/branch.md, tailored to [X](wild.md). It works with arbitrary local ranks on the pure first branch group. It does not evaluate the mixed spin or solve the moving $G$ tests of C08.

## 1. Projection

Let $k$ be the working field, $K=k(\zeta_3)$ quadratic. Use $d=-2$, $h=0$, $U=[-9]$, the reflected frame and the notation of reversebridge:columns. Put $A=\operatorname{Res}^1_{k(\sqrt[3]c)/k}J'$ and $B=A/\Delta R_0$. Write $D,D^\chi$ for the two triple differences. For the ordinary and sign sides respectively use subscripts $Y,X$. At each place write

* $L_{Y,v},L_{X,v}$ for the scalar Kummer groups on the CM curves $E(\pm c)$, assumed **equal for the two labels**, on each side separately,
* $P_{Y,v},P_{X,v}$ for the pure first branch conditions,
* $I_{Y,v},I_{X,v}$ for the projected second conditions.

Suppress $v$ to denote the corresponding scalar global Selmer structures, as opposed to the global projections of the full branch groups $Y_B,X_B$. The quoted local results give
$$
 I_{Y,v}=P_{X,v}^\perp\subset L_{Y,v}=L_{X,v}^\perp
              \subset P_{Y,v}
$$
and the analogous inclusions with signs reversed. The pure first primary pairing is the sum of local alternating forms on $P_{Y,v}$ of radical $L_{Y,v}$, and likewise for $X$.

Suppose the two final scalar cuts give
$$
                 L_X=\langle c\rangle,\qquad L_Y=\langle\gamma\rangle,
                 \qquad c,\gamma\ne0,
             \tag{Y1}
$$
and that $z=(-w,-\gamma)\in Y_B$. Then $I_X=L_X$ by the torsion column $(U,c)$, and $I_Y=L_Y$ by $z$. We have
$$
 \begin{array}{ll}
 Y_B=(P_Y,0)\oplus\langle z\rangle,
 & X_B=(P_X,0)\oplus\langle (U,c)\rangle,\\[2pt]
 P_Y/L_Y\simeq\displaystyle\bigoplus_v P_{Y,v}/L_{Y,v},
 & P_X/L_X\simeq\displaystyle\bigoplus_v P_{X,v}/L_{X,v}.
 \end{array}
 \tag{Y2}
$$
Indeed the first line follows from the global second-coordinate bound. The second follows by Poitou–Tate for the inclusions $L_{Y,v}\subset P_{Y,v}$ and $L_{X,v}\subset P_{X,v}$. The respective cokernels are dual to $L_X/I_X$ and $L_Y/I_Y$, both zero. In particular the radicals on the pure first groups are **exactly** $L_Y,L_X$. This last use of surjectivity matters. A nonzero projection of a single vector modulo the local radical need not have a nonzero global pairing in an arbitrary subspace.

Assume finite $3$-primary Tate–Shafarevich groups of $B,B^\chi$ and the two CM elliptic pairs. Write $\mathcal A,\mathcal A'$ for the groups on $B,B^\chi$ respectively. The whole sign radical on $X_B$ is the span of the two torsion boundaries $(c,0),(U,c)$, by (Y2). Consequently $\ker(D^\chi:\mathcal A'\to\mathcal A)$ is nondegenerate. The CM elliptic groups vanish. Indeed on either elliptic pair the sign kernel is zero by (Y1) and the torsion boundary $\pm c$. The ordinary kernel has dimension at most one. The quotient of their orders is a square by adjointness and the square orders of the two finite groups. So the ordinary kernel also vanishes. Their composition is multiplication by $-3$, proving the claim.

The isogeny $h_D:E(-c)\times E(c)\to B$ of C07 §2 has kernel killed by three. Multiplication by three factors through $h_D$ and its complementary isogeny, in both orders, hence $3\mathcal A=3\mathcal A'=0$. In particular
$$
 D\mathcal A\subseteq\ker D^\chi,\qquad
 D\mathcal A=(\ker D^\chi)^\perp .
$$
Nondegeneracy gives $D\mathcal A=0$ and then $D^\chi\mathcal A'=0$. Thus on both sides the whole primary radical is the Kummer image. If the lower functional of reverselower:obstruction vanishes on $Y_B$ for $z$, then $z$ is actually Kummer. On the opposite side the classes representing $\mathcal A'$ are precisely the pure first classes modulo $\langle c\rangle$. One must still test them for the actual **second** lift in spin.md. The number of those tests is $\sum_v\dim P_{X,v}/L_{X,v}$. Each copy of X contributes ten, and each split sextic of C08/donor6.md contributes two.

## 2. Four terminal primes

Take the four simple split terminal primes of C08/branch.md, where $c$ has nonzero valuations. On both sides $P_{*,v}=L_{*,v}=I_{*,v}$ is the ramified line of $c$. At the moving good $G$ primes all three structures are unramified. Suppose before the four primes the groups $L_X^{\rm old},L_Y^{\rm old}$ both have dimension four, the first has evaluation rank four, and the second has rank three and kernel $\langle\gamma\rangle$. Assume the local memberships of $c,\gamma,z$ after specialization.

Then (Y1) follows by transverse reciprocity. For any new sign class the four valuations must annihilate the three old ordinary readings, hence span at most one dimension. The unramified kernel is zero by the rank four on the sign side. On the ordinary side the rank four forces every class to be unramified and hence in the old kernel. This proves the assertion.

Moreover the old sign group $P_X^{\rm old}$ has evaluation rank four because it contains $L_X^{\rm old}$. Put
$$
                 \mathcal X=\ker\left(P_X^{\rm old}
                         \longrightarrow\mathbf F_3^4\right).
$$
Assume in addition $I_Y^{\rm old}=L_Y^{\rm old}$. Then $P_X=\mathcal X\oplus\langle c\rangle$. To see this, the inclusion of the right side is immediate, with independence by the valuations of $c$. By Poitou–Tate before specialization, the dimension of $P_X^{\rm old}/L_X^{\rm old}$ is at most $\sum_v\dim P_{X,v}/L_{X,v}$, with equality if and only if $I_Y^{\rm old}=L_Y^{\rm old}$. Here the latter equality is **an additional preparation requirement**. It suffices to choose the old ordinary generators to lie in the projected second condition, for instance by zero localization at the places where $I_{Y,v}$ is smaller than $L_{Y,v}$. With that requirement, the dimension of $\mathcal X$ is exactly the sum in (Y2), proving the result. Equivalently the old $I_Y$ evaluations have rank three and bound the new sign valuations directly. The equality of the old groups follows from rank three and inclusion of $\gamma$.

When all old evaluations are fixed, this supplies the fixed representatives of C08/spin.md hypothesis 2, conditional on the vanishing of the first functional. It requires no explicit construction of individual sign probes whose localizations form a basis modulo $L_X$. The local values of such a basis necessarily include directions pairing nontrivially with $w$ at a copy of X. Requiring each of these directions separately to annihilate $w$ there would lose a required direction.


## 3. Removing the constant obstruction when $u=U$

C27/fixedbranch.md §§2–4 already gave the argument of §§1–2 with prescribed local ranks. The issue with the $u=U$ specialization in §4 of that note was how to exclude the residual constant lower test $(j\gamma,lw)$ with $l\ne0$. A copy of [X](wild.md) supplies this exclusion, independently of the four terminal evaluations or the lift comparison.

Indeed at X both signs of $\gamma$ are zero. I claim
$$
                         w\notin I+W(M_0).                         \tag{Y3}
$$
The unit values of $W(M_0)$ have possible nonzero depths $1,4,7$. If a unit class in $W(M_0)$ has depth four with leading coefficient $\pm K$, it has zero digit at five after representing it in $1+\theta^4\mathcal O_F$. To see this, the ratio $H$ is a unit and $X=1+H$ has valuation one modulo three. The depth-four condition on $[1-X]$ forces $v_F(X)=4$. The class $[X]=M_0-[1-X]$ then has no principal digit at one after removing its valuation, by the formula $M_0=[-C\kappa/D]$ in X. A unit cube cannot change that digit. Thus $1-X$ has zero digit at five. Since $I$ starts with the line of $c$ at four and has no fifth digit, the desired depth-five element $w$ cannot occur in the sum. This proves (Y3). Every pure second branch vector has its second entry in $I$, proving the required exclusion.

Precisely the same local profile excludes $w$ from all three old ordinary scalar groups $Y_e,Y_0,Y_T$. The labels $M_0,T$ both have valuation one modulo three. The sign class $u=U$ has depth two and is excluded from all three sign scalar groups. These exclusions are simultaneous and remain true under every auxiliary change away from this place.

To avoid any dependence on a single uncancelled symbol in the norm-product prescription, one may take **three** identical copies of X. Their total degree is $72$, divisible by six, and their contributions cancel in all cubic ray sums. The local quadratic characters are trivial. They are neutral on each of the three scalar indices and add thirty dimensions to each pure first pairing. This is compatible with the split or inert schedules of C27, although it increases the size required for the mixed comparison.


In fact for the original ray sums of C08/result.md a **single** X copy works. Its $m$ can be taken as $\kappa D$ since $N(1+h_+)=(\kappa D)^2$. Then $d_*=m^2-1$ has class of depth at least eight, annihilated by the depth-five $w$. Also $(w,c)=0$ by X, and $\gamma=0$ locally. Thus each required local symbol vanishes, with no change in the quadratic ray. A further list of imposed Frobenius conditions may have additional compatibility requirements.

## 4. A fixed companion pairing comparison

Take $u=U$, $d=-2$ and the fixed-character two-norm inputs of C08/result.md. In this paragraph $P$ denotes its second norm polynomial, not the earlier pure branch group. Use representatives $C,D$ for $\gamma,w-\gamma$ of norm one, possible by the norm-one description of the anti-invariant classes. With $s=vd'$, put
$$
   G=\operatorname{Im}(Cs^3),\quad H=\operatorname{Im}(D(d')^3),\quad
   P=\operatorname{Im}(C\bar D v^3).
$$
Thus $c=[H/P]$, $M=[GHP]$, $T=M-U$ and $M_0=M+U$. Suppose $\gamma$ belongs to both ordinary scalar groups, at $T$ and at $M_0$. This implies $U\cup\gamma=0$ since both torsion labels pair trivially with it locally. Choose a fixed sign primitive
$$
                             dJ=-U\cup\gamma.
$$
Any extra ramification is placed among the old sites. Write $p$ for a global branch cochain with $dp=c\cup w+U\cup\gamma$.

Take an ordinary character $\eta$ admitted at $T$ whose only nonzero old localizations with nontrivial conditions are at its private split primes. At those assume $w=\gamma=0$, impose type $G$ with $T=\eta$ ramified, and allow $U$ unramified arbitrary. Ensure $\eta$ vanishes at the four new $H,P$ primes and at all fresh $G$ primes, and assume all other relevant data unramified outside the specified places. Thus $(0,\eta)$ belongs to the combined lower test: at private $G$ primes the second entry may be arbitrary, as the branch is unramified and $M_0$ is ramified. Then, with the local choices specified below, vanishing of $\mathcal P(0,\eta)$ implies
$$
 \operatorname{CT}_{Y_T}(\gamma,\eta)
       \ \doteq\ \sum_{q\ {\rm private}}\operatorname{inv}_q(\eta\cup J).
                                                     \tag{Y4}
$$
The symbol $\doteq$ means up to a common nonzero scalar. This formula uses a fixed primitive with no dependence on the norms beyond the local choices.

For the proof work over $K$, dividing the resulting invariant by two. Use compatible roots $a_C^3=C,a_D^3=D$, with the chosen involution inverting both roots, and use the product root $a_C^2s/\bar s$ for the paired tangent ratios as in [L](fixed.md) §5. For a norm-one coefficient $E$ with chosen cube root $a$ and associated character $e$ write
$$
                       \ell_a(t)=\frac{a t-a^{-1}\bar t}{2j},
                         \qquad j^2=-3 .
$$
Its three conjugates multiply to $\operatorname{Im}(Et^3)/(-12)$ by direct expansion. Take the weighted primitives of reverselower:rays for these elements, with the character as index, and with the product-cocycle correction used in C08/result.md. Denote the resulting cochains by $N_H,N_P,N_G$ for $(a_D,d'),(a_C/a_D,v),(a_C,s)$, respectively. With $B=[-12]$, their differentials are
$$
 \begin{split}
 dN_H&=([H]-B)\cup(w-\gamma),\\
 dN_P&=([P]-B)\cup(-w-\gamma),\\
 dN_G&=([G]-B)\cup\gamma .
 \end{split}
$$
In particular
$$
               b=-p+N_H+N_P-N_G+J,\qquad db=-T\cup\gamma .
$$
Here $3B=0$, and $-(U+M)-U=-T$. This is a companion lift cochain in the common normalization of reverseupper:central. Multiplying the differential by its fixed scalar $j_1$ only rescales the final pairing.

At the private primes use the same local embedding for the cube roots in all three expressions, paired with its image under the chosen involution. All three coefficients have cube roots locally. On the two split components let $\tilde s=a_Cs,\ \tilde d=a_Dd'$ with the inverse-root convention on the other component. Require $\tilde s$ close to a scalar unit, not exactly scalar, with $G$ vanishing to first order. Take $\tilde d$ a generic pair of units so each of the three $\operatorname{Im}(\zeta^i\tilde d)$ is a unit. For $N_G$ the near-zero factor has weight zero. The other two factors are opposite modulo the prime, hence equal as cube classes, and their weights cancel. For $N_H,N_P$ the factors indexed by $i,-i$ agree up to a common factor modulo the prime:
$$
 \operatorname{Im}(\zeta^{-i}\tilde s/\tilde d)
       \equiv -\,\frac{\tilde s}{N\tilde d}\,
                     \operatorname{Im}(\zeta^i\tilde d)
                         \pmod q ,
$$
where $\tilde s$ on the right denotes its scalar residue. The indices give opposite weights and the common scalar disappears in their sum. The product-cocycle corrections are zero locally because $w=\gamma=0$. Thus $N_H+N_P-N_G$ is locally zero there.

The class of $T$ can be prescribed freely, independently of the generic pair $\tilde d$, by changing the leading coefficient at the simple $G$ root. Since $P/H$ is a local cube, $c=0$. The paired ratios are near $-1$. Their model labels are both $M$ and the product root $a_C^2s/\bar s$ is close to one. The roots near $-1$ therefore give opposite residual offsets before summing the two lower entries, as in [M](equal.md). The paired entries sum to zero. The local actual branch and omitted lifts $p_v=q'_v=b_{0,v}=0$ and the zero lift of the companion class $\gamma$ are available. Consequently the local difference of the companion pairing and the appropriately signed lower row $\mathcal P(0,\eta)$ is the invariant with $J$ alone. At every other place with nontrivial conditions $\eta$ vanishes. Elsewhere unramified terms give zero. This proves (Y4).

When $U,\gamma$ are nonzero, their characters are independent over $K$ by their distinct signs. The Frobenius reading of $J$ at an auxiliary prime split on $w,\gamma,U$ can be varied by the commutator of these two characters, leaving fixed any other abelian readings over $K$. As in [M](equal.md), one may also use a pair of private split $G$ sites for $\eta$ with $U$ nonzero and with cancelling weighted $U$ readings. Choose a nonzero central difference so that (Y4) is nonzero. This works if the private sites are initially free of further incompatible Frobenius restrictions. For example a fixed field already containing the primitive could constrain this variation.

If the final groups at $T$ have $X_T=\langle T,c\rangle$ and $Y_T=\langle\gamma,\eta\rangle$, the nonzero pairing is sufficient for $c$ Kummer by the square-order argument of [M](equal.md). This note leaves open the simultaneous realization of these ranks and of the vanishing of $\eta$ on all moving primes, as well as the mixed comparison grid.
