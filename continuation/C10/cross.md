# C10. Adjusting the exceptional cross pairing at the primary step

Assume primary.md, and suppose every active pole, if any, is $1\bmod9$. Write $k$ for the field of the tangent construction before its first deformation, $L/k$ for the line field and $k',k''$ as in primary.md. We prove that the simultaneous primary specialization there can additionally be required to have
$$
       B^{\rm pair}_{B}\big(\Delta, e_- y\big)=0,\qquad
       \Delta=(p_B\mathcal X-Z_B^{\rm actual})/\lambda ,
       \quad \Delta=e_+d+e_-y.                                 \tag{1}
$$
The notation means the primary pairing on the ordinary opposite first Selmer of the exchanged pair, the actual length-two point Kummer and the adjoint to the pair as in lower.md. On the opposite first pair module $e_+$ has sign $1$ and $e_-$ has sign $\sigma$, with $e_+$ the difference and $e_-$ the sum of the two axes. A fixed normalization of these two lines can be used throughout. In particular $e_-y$ has image a nonzero constant times $u y$ on the original first module with this sign. The argument uses no rank or finiteness assumption. This is the additional test identified by C26 in the length-two to length-three transition.

## 1. Reduction to one primitive

At every active pole $y_0=0$ locally by lower.md §§4–5 since the prescribed reading $(\#\kappa_v-1)/3$ vanishes modulo three; here $y_0$ is the negative-ordering character identified in (2) below. At places over three, either $\psi=0$ after ordering or $y_0=0$ by the cyclotomic numerator calculation and the other completions of lower.md §§3–5. At good scalar-ramified places of primary.md the line field splits after at most an unramified quadratic change. At the other places away from three and the active poles the two pure axes have good reduction after splitting the signs, since their coefficients have valuations divisible by three. These statements include numerator primes away from three, where only the mixed factors can be bad. Thus at all places where $y_0$ can be nonzero, after that sign change the ordinary opposite local conditions on the two pure axes agree in our coordinates. In the good case they are both unramified, and when $\psi=0$ the axes are isomorphic by a scalar change preserving the first generators. Descent by restriction and corestriction proves that projection to either $e_+$ or $e_-$ preserves the ordinary opposite condition at these places. At every remaining place the $e_-$ component of $\Delta$ is zero in cohomology by (2), so both components of this particular class still satisfy the condition. Since $\Delta$ is an ordinary opposite Selmer class by the bottom exactness in lower.md §1, both summands in (1) are separately Selmer. By alternation only the pairing between the two summands is needed.

Before specialization we have
$$
    y=y_0,\qquad
    d=d_0+c_0\operatorname{Cor}_{E(t)/k'(t)}
                      [1-t/\xi]_{\rm add},\qquad c_0\ne0,         \tag{2}
$$
where $d_0,y_0$ are over $k$. The bracket is the Kummer class in the **additive** basis over $E$, which contains $\zeta$. Indeed on the line kernel the actual pair has the affine first centers of primary.md §10, and the chosen lift adds $g_i p$ at each deformed root. Its pair adjoint has zero sum and is in the difference line with coefficient a nonzero fixed multiple of $\chi(g_i)$. These are exactly the geometric residues of the indicated additive corestriction. There is no other ramification, including at infinity, by primary.md §§7,10. Subtracting these terms gives classes coming from the constants on the projective line, identified at zero with those over $k$. By primary.md §10, $y_0$ agrees up to a nonzero scalar with the auxiliary negative-ordering character of lower.md on the line kernel and hence everywhere since $H^1(G,\mathbf F_3(\sigma))=0$ by the positive abelianization. In particular its restriction to the line kernel is nonzero. We use a fixed cocycle $y=y_0$ over $k$.

Take the displacement convention $g=n(a,C)s$ for a positive element followed by the sign complement. Put $\Psi(g)=p(a)$, a cocycle of sign $\chi\sigma$, a nonzero fixed multiple of $\psi$. Use the first-layer compatible bases on the pure pair. Its length-two action from $e_-$ to the bottom $e_+$ is the off-diagonal digit
$$
                         c_1\Psi(g)\sigma(g),\qquad c_1\ne0.
$$
In fact the two pure first digits are $t+\alpha+\psi$ and $t+\alpha-\psi$, with signed interchange by ordering, so conjugating the diagonal digits to the sum and difference basis gives this formula. The scalar and every common digit cancel. Use $\mathbf F_3$-linear splittings through length two, possible since $\lambda^2=-3$, diagonal on the common reference pair.

There is a continuous cochain $C:\Gamma_k\to\mathbf F_3(\chi)$ with
$$
 C(gh)=C(g)+\chi(g)C(h)+\Psi(g)\sigma(g)y(h).                    \tag{3}
$$
Indeed the class $\Psi\cup y$ vanishes locally. At three at least one of $\Psi,y$ is zero in cohomology after ordering, hence before, and at all active poles $y=0$ locally. At an additional ramification place of $y$ away from three the line data are split after degree two by lower.md §5, and at all remaining places the two classes are unramified. This proves the assertion by the local-global injection for $\operatorname{Br}(k)[3]$. The cochain is unramified away from a finite set, by viewing (3) as the extra coordinate of a finite triangular representation. In particular $C$ restricts to an additive character on the root field $E$, since $\Psi$ vanishes literally on its group and $\chi=1$ there.

For a specialization satisfying primary.md choose local length-two pair Kummers lifting $e_-y$ with that literal first cocycle. Write $c_1 C_v$ for their second coordinate on $e_+$, so $C_v$ satisfies (3) locally. Then the cross pairing of (1) is up to a fixed nonzero factor
$$
                 \sum_v\operatorname{inv}_v((C_v-C)\cup d).      \tag{4}
$$
Indeed take a global cochain lifting $e_-y$ with second coordinate $c_1 C$ on $e_+$. Its differential divided by $\lambda$ has zero $e_+$ coordinate by (3), and hence pairs identically to zero with $e_+d$ by the product polarization. The global primitive in the primary pairing can be taken zero. The local terms are precisely (4). At good places where all data are unramified, take unramified local lifts and the terms vanish.

## 2. The extra ray condition

Include the data of (3) in all protected sets. At the final designated prime the line Frobenius can be read as $r=(+,-)$ in the frame of the chosen root, so $\Psi$ is identically zero locally. The local $y$ is unramified of sign $-$ and hence a coboundary. Lift the primitive of this coboundary in the $e_-$ direction, giving a local Kummer coboundary with $C_v=0$ since the off-diagonal digit is zero. The character $d$ has fixed nonzero inertia by (2), since exactly the indicated simple root has order one. Thus the last term of (4) is a fixed nonzero multiple of the Artin reading of $C|_E$ on the designated prime. Use the identification of $\mu_3$ with the additive group given by the chosen $\zeta$ at this root. Changing a transported frame changes the inertia convention and the cyclotomic basis together and leaves this local invariant unchanged.

The other terms are fixed by the local prescriptions and can be computed before choosing that prime. We next vary this additional Artin value arbitrarily without changing any of them. The primary lower-character adjustment in primary.md §6 uses changes of units at a prime unramified in $C$, so it has zero effect on this new condition. The quadratic adjustment of §7 uses an order-three change at another unramified prime and likewise has zero effect. All those adjustments keep scalar and pair data unramified at good places. The probe of §6 was selected before $C$; to ensure it is unramified there one may modify $C$ by a global Kummer character with prescribed local restriction, by weak approximation. This is possible since $\Psi$ vanishes there and (3) restricts to a character. Include any new ramification among the protected places. At the quadratic auxiliary prime simply avoid all ramification of (3).

## 3. Independent central choices

Choose the labels of primary.md §4 with the same sign pattern there, and in addition require
$$
             R=\sum_{i=1}^9 x_{\rm mid}(g_i)\ne0.                \tag{5}
$$
This is free. The three labels at each chosen sign for a fixed original root differ by the positive center, whose action on the middle coordinate of $x$ is translation by a nonzero constant. The center has zero displacement; it does not change the sign, upper reading, or the nonvanishing of primary.md (10). Here and below the nine indices refer to one distinguished cluster at the initial primitive $b_0$, with conjugate clusters given by its 108 translates.

Choose one further good prime of $k$, split completely in $L$, unramified in all the old data including $X,C,y$, and with a chosen Frobenius $F$ such that $y(F)\ne0$. This is possible by the restriction property following (2) and Chebotarev. At the designated single local copy in the moving step of primary.md, with $s$ sufficiently small, all boundary roots split. Prescribe the conjugate centers $g b_0$ by weak approximation with
$$
                           a_g=v(1-1/(g b_0))\bmod3 .
$$
One may use pairwise distinct units $g b_0$ with any such orders since the residue field can be arbitrarily large and the orders may also be increased by multiples of three. In case of extra primitive orbits take all further orders zero. For sufficiently small $s$ every root of the cluster at $g b_0$ has the same indicated order relative to the parameter input one.

Let $S=\sum_i m_i$, $S_g=gS$ for this cluster as in primary.md. Impose
$$
                           \sum_g a_g S_g=0 .                   \tag{6}
$$
Switch one interpolation root of the final polynomial at this chosen completion from near zero to near one. The scalar remains unramified, since each cluster has nine elements. The class $\mathcal X$ remains unramified by (6), primary.md (7), and triviality of the line group at this place. Thus the original local Kummer condition holds by good reduction. Both summands of $\Delta$ are unramified here, by (2) and the upper part of (6). Accordingly (4) has zero contribution there for either input. All other copies of the completion use zero inputs, and the old total parities are unaffected.

The Artin value of $C|_E$ for the interpolation ray changes, up to one common nonzero factor, by
$$
                 \sum_g a_g\,D_g,\qquad
                 D_g=\sum_{i=1}^9 C((gg_i)^{-1}F(gg_i)).         \tag{7}
$$
Here lifts of $g,g_i$ to the absolute group are understood. Indeed the character is unramified at these roots, so its value on the interpolation ratio is the valuation times the Frobenius reading transported to that root. Taking the representative of the distinguished label identifies that reading with the stated conjugated argument. There is no additional cyclotomic sign in Artin evaluation of an ordinary additive character.

By (3), for $h$ any lift of a line element and $F$ in the line kernel we have
$$
              C(h^{-1}Fh)=\chi(h)\big(C(F)-\Psi(h)y(F)\big).
$$
Write $\epsilon_i=\chi(g_i)$, $E_0=\sum_i\epsilon_i\ne0$ and $Y_0=\sum_i\epsilon_i\Psi(g_i)$. Then
$$
 \begin{aligned}
        D_g&=\chi(g)E_0 C(F)-
                \big(\chi(g)E_0\Psi(g)+\sigma(g)Y_0\big)y(F),\\
        (S_g)_{\rm top}&=\chi(g)E_0 p,\\
        (S_g)_{\rm mid}&=\sigma(g)(R+Y_0)+\chi(g)E_0\Psi(g).
 \end{aligned}                                                  \tag{8}
$$
The last two formulas use the flag action of primary.md §1. In particular the difference between $D_g$ and a fixed linear functional of $S_g$ is
$$
                               \sigma(g)R y(F).                  \tag{9}
$$
The vectors $S_g$ span $W=u^\perp$ by primary.md §4, and $W$ has no quotient of sign $\sigma$. Indeed an equivariant map to that sign would have to vanish on the lower plane and on $p$ by the distinct sign characters, then on the middle by positive displacement of $p$. Hence $S_g\mapsto\sigma(g)$ cannot be the restriction of a linear functional, since such a functional would automatically be equivariant on the spanning set. By (5) and $y(F)\ne0$, the linear form in (7) is nonzero on the kernel in (6).

Choose one set of orders giving a nonzero change. Take two available interpolation roots at this completion, independently near zero or near one, allowing every multiple of that change. All choices of the primary deformation, including the orders $a_g$, are made **before** the final interpolation. In particular there is no dependence of the protected old data on which of the final alternatives is used. The new adjustment changes no quadratic ray character since the line field is split there. It can change the lower-character demand, which is then corrected by primary.md §6 as explained after (4). The three ray choices therefore impose simultaneously the required quadratic sign, the lower coordinate zero and the prescribed value in (4). The same one-prime argument in primary.md §§7–8 finishes the proof of (1).
