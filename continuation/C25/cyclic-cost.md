# C25. The third collision with nontrivial cyclotomic character

Use the branch marking and unramified local orbits of [C12/cyclotomic.md](../C12/cyclotomic.md) §§1–4. Under the assumptions of [last-skew.md](last-skew.md) we may replace $\Gamma'$ throughout §1 by $\Gamma$. The same replacement applies to the joint comparison (164) in [dual-stop.md](dual-stop.md), assuming there as stated that $j=J_{dr}$ vanishes on $\Gamma$. In this note $j_{\rm sc}$ denotes a distinct scalar term.

On $\Gamma$ remove the scalar first twist as usual. In a signed integral basis the action through degree three is
$$
                  I+\lambda^2 j_{\rm sc}I+\lambda^3 B_3
                                     \pmod{\lambda^4}.
$$
The second coefficient is scalar by the polarization calculation at (167), since both its off-block and internal skew parts vanish here. Use integer lifts of the previous digits. Then $B_3$ is additive on this group and symmetric modulo $\lambda$. Indeed the scalar second term commutes with everything, and a carry at order two starts at order four. Writing $\nu$ for the cyclotomic multiplier and $\chi_{\rm cyc}=(\nu-1)/3\bmod3$, comparison of the order-two terms gives
$$
                     j_{\rm sc}=-\chi_{\rm cyc}/2=\chi_{\rm cyc}.    \tag{196}
$$
Here $\lambda^2=-3$ and $\mu_3$ is already defined. In the joint comparison with the fourth cost use exactly the signed product of (246). Both readings in (181) double. In (164) the signed product likewise doubles $a,b'$ and the fourth entry is not needed. The adjustments of the three second translations and of $c,\tau$ are unchanged.

Use the height-two tails with prescribed branch torsors as in C12/cyclotomic.md §2. For (164) only the scalar matching through degree two is needed at this step, and in the joint fourth case use all of (246). The projected second at a branch is the second Kummer of $a_i P e$ since $P$ commutes through length three. Thus the actual third comparison exists in both cases. Over the chosen completion the old action on the first module is trivial, and its degree-two correction is scalar on all three coordinates. In particular the local expansion (140) of [collision.md](collision.md) is unchanged. The third digit on $r$ has no upper, so the additional scalar action at degree two does not affect its differential.

On the complete local branch the torsion representative (141) now satisfies
$$
\begin{aligned}
       c&=a_i\tau,\qquad Z_r=z\tau,\\
       Z_e&=a_i(\tau^2/2+j_{\rm sc})+m\tau,\\
       W_r&=a_i K_r+z(\tau^2/2+j_{\rm sc})+n\tau+d_{i,r}.           \tag{197}
\end{aligned}
$$
The term $K_r=(B_3 e)_r$ is unramified. The formula follows by expanding the action on the numerator $a_i e+\lambda m e+\lambda z r+\cdots$ of the torsion lift, then dividing by $\lambda$. A product of the order-two scalar with the moving scalar first derivative on $a_i e$ has no $r$ component. For the cost against $C_2$, replace the $r$ digits by the corresponding projected ones, including $K_r=(B_3 P e)_r$, retaining $Z_e$ from $N_2$ as in (164).

The value of (140) therefore has an extra $2a_i z j_{\rm sc}\cup\tau$ relative to the substitution in collision.md. To evaluate its cyclic term let $\partial$ be the connecting homomorphism for the **constant** extension of $\mathbf F_3$ by $\mathbf F_3$ via $\mathbf Z/9$. Then
$$
      [\tau^2\cup\tau+\tau\cup\tau^2]
                      =2\partial\tau=-2\chi_{\rm cyc}\cup\tau .     \tag{198}
$$
For the first equality the universal cocycle on the cyclic group with coordinate $\tau$ has sum $\sum_{t=0}^2(t+t^2)=2$ in the first-generator row. This sum identifies the class in degree two, since it vanishes on coboundaries and gives one on the carry cocycle for $\partial$. For the second equality take a lift of $\tau$ as a Kummer cocycle in $\mu_9$. Such a lift exists by adjoining a ninth root of its Kummer representative. With a compatible geometric generator the action on $\mathbf Z/9$ is multiplication by $1+3\chi_{\rm cyc}$, so the constant differential of that lift divided by three represents $-\chi_{\rm cyc}\cup\tau$.

By (196)–(198) the extra term cancels the cyclic term. The remaining branch class is exactly
$$
                      (a_i^2 K_r+a_i d_{i,r})\cup\tau .
$$
Use corestriction for each orbit of unramified local roots as in C12/cyclotomic.md §4. The normalized valuation sum is still two modulo three on the identity tail, and the other tails contribute only units to the extra unramified reading. The possibly ramified $d_{i,r}$ terms must be retained as full symbols for global reciprocity. This proves (142) with no cyclotomic restriction, and its simultaneous version with (148) under (246). In particular (180) can be arranged whenever the rank or kernel criterion of last-skew.md §1 holds on the full rotation kernel. The other requirements there remain in force.
