# C10. A smaller second obstruction after the conic construction

This is a conditional reduction, not a solution of the remaining problem. Use C10/conic.md, C26/quadratic.md and C10/twosign.md. Take a common scalar, retain the full two signs, and suppose that the two signed first Selmers of the exchanged product $B$ have dimensions $3,0$ in marked and opposite signs. Thus its three-primary Tate–Shafarevich groups vanish by the genuine rank witness, even parity and first torsion. The three marked-side classes have basis the projected mark $p\eta$, the first torsion $m$, and the independent rank witness $H$.

Let $p:J\to B$ be the primitive pair adjoints and $i:B\to J$ the inclusion, so that $pi=3$. Put $C=\ker p$ on the connected part. At three the map $p$ is surjective on Tate lattices by independence modulo $\lambda$ of the two reduced axes and perfection of the original pairing. Thus the component group of the kernel is prime to three and we can work with the exact sequence $0\to C\to J\to B\to0$ at three. Use the dual sequence with $r:J\to C^\vee$. The signed shifts are those for which the first maps are equivariant. Over the ordering field the lower $U\subset J[\lambda]$ is the image of $B[\lambda]$, and
$$
              C[\lambda]=V=U^\perp,\qquad C^\vee[\lambda]=P=M/U .
$$
In this note unmarked Tate–Shafarevich groups refer to the three-primary groups. Assume all relevant finiteness hypotheses for duality.

## 1. A reduction at the first two physical layers

Take one active place $v_0$ of scalar class $t=0$ where $H$ has a nonzero unramified good-axis reading, and at least one other active place with $t=-\alpha$. These can lie over the same rational prime. Suppose $\eta$ lies in the original first Selmer group. Let $Y_2$ be any class in $\operatorname{Sel}_3(J)$ on the object with the original marked first kernel. Its first reduction $Y$ is an opposite-sign first class. Then up to changing $Y_2$ by a bottom inclusion of a multiple of $\eta$, it has a global cohomological lift
$$
                       s\in H^1(k,C[3]).
$$

Indeed $pY=0$ in cohomology by the opposite first Selmer of $B$. Choose $Y_2$ with first cocycle in $V$, by lifting a coboundary on the first pair vector space. Then $pY_2/\lambda$ is a global first pair Selmer class in the marked sign by bottom exactness. At an active place the first value in $V$ can be represented in $U$ after a coboundary in $V$ itself. Here are details for this assertion. The middle projection of every zero-upper local class represented in $V$ is a multiple of $\alpha$ by C10/twosign.md §§2,4. To kill it by a coboundary one generally needs an **upper** vector. For this reason the asserted reduction here requires the following additional condition:
$$
 \text{the chosen global literal lift of $Y$ to $V$
       has zero middle at the two active places.}                 \tag{M}
$$
A sufficient condition is that the whole opposite first Selmer comes from $H^1(k,U\chi)$. Then one uses these global lower representatives. No general vanishing of the local middle has been assumed silently.

Under (M), compare with the following local Kummer lifts of the lower cocycle. The two ordinary pair directions lift by $i$; their projections under $p$ vanish through length two by $pi=3$. At $t=0$ the extra direction $\alpha w_3$ is the coboundary of the middle, and lifting that coboundary using $q_C$ still has projection zero through length two. Indeed $p q_C$ is divisible by $\lambda$, and $B[\lambda]$ is locally trivial. At $t=-\alpha$ use the unramified cocycle on the mixed invariant vector $v$ of C10/twosign.md §4, which belongs to $C$ and projects to zero. This proves that $pY_2/\lambda$ belongs at both places to the projection of the original marked first local condition. That projection is just the line of $p\eta$, with zero exceptional-axis reading by C10/stopping.md. At the zero-scalar place this excludes any $H$ component, since the other two basis classes vanish on the good axis. At the negative-scalar place it then excludes any $m$ component since its exceptional-axis digit is $-\alpha\ne0$. Thus $pY_2/\lambda$ is a multiple of $p\eta$. Subtract its bottom inclusion as above. Exactness at the three-torsion level supplies $s$.

## 2. Locating the obstruction on $C$

For such $s$, let $\bar s\in H^1(k,C)$ denote the image in Weil–Châtelet cohomology. At every place $v$, $\bar s_v$ maps to zero in $H^1(k_v,J)$, since $Y_2$ was a Selmer class. Thus it is a connecting class $\partial Q_v$ for some $Q_v\in B(k_v)$, modulo the harmless prime-to-three component. The local class $\lambda\bar s_v$ is the image in $H^1(k_v,C)$ of the ordinary first B-Kummer of $Q_v$, included along $U\subset V$, up to a common sign. In fact lift $Q_v$ geometrically to $i(Q_v/3)$, apply $\lambda$ and take Galois differences. The resulting primitive has pair denominator $\lambda$ and is killed by projection, proving the formula. Over a nonsplit cyclotomic sign one uses the signed maps, or restricts to that quadratic extension and descends.

Consequently $\lambda\bar s$ is locally trivial wherever the inverse first local condition on $U$ via $C$ contains the ordinary pair condition. This holds at the negative-scalar active places by the mixed unramified invariant vector, the distinguished elliptic Kummer line $\alpha w_1$, and the coboundary $\alpha w_3$ in $V$. At a zero-scalar active place the only possible discrepancy is the unramified good-axis component. At good unramified and split scalar-switch places inclusion follows by unramified cohomology and the common first scalar graphs, respectively. The three-adic cases need a separate calculation.

If the only possible discrepancy is the one unramified component at $v_0$, and there is a global first Selmer class on $C^\vee$ in the dual sign with nonzero exceptional-axis ramified reading there, then this discrepancy vanishes. Pair the global reduction of $s$ and that test by global duality at the first level. At the other places the local contributions are zero by the preceding inclusion and local duality, and at $v_0$ the single possible component is detected.

If in addition **the image in $J$ of this lower part of $\mathrm{Sha}(C)$ is zero**, then $\lambda$ kills the image of every $Y_2$ in $\mathrm{Sha}(J)$. In particular a length-two Selmer lift of $\eta$ in this system would give the desired vanishing after taking the corresponding sign. The sign at this last application must be checked: the input $Y_2$ above has opposite first reduction, so the immediate conclusion is $\lambda:\mathrm{Sha}(J)[3]\to\mathrm{Sha}(J^\chi)$ zero. This does not, by itself, make $\lambda:\mathrm{Sha}(J^\chi)[3]\to\mathrm{Sha}(J)$ zero. To conclude via duality it suffices to know $\mathrm{Sha}(J)$ has exponent three, for instance from $\mathrm{Sha}(B)=\mathrm{Sha}(C^\vee)=0$ and the isogeny $J\to B\times C^\vee$ whose kernel is killed by three. Equivalently, with any marked lift $X_2$, test $\eta$ against $\mathrm{Sha}(J)$ by the identity
$$
       \langle\eta,Y_2\rangle=\pm\langle X_2,\lambda Y_2\rangle .
$$
This is the precise use of the reduction in §1.

## 3. Outstanding issue

It would be enough to have both first groups on $C^\vee$ exhausted by rank with a nonzero exceptional-axis dual test. Counting only top projections of those first groups does **not** prove this. In fact at $t=-\alpha$ the local inverse via $C$ on $U$ already has dimension three, and its image on $C[\lambda]$ has dimension two because one line is a coboundary. The entire local first Kummer on $C$ has dimension two there. Its projection onto the middle is therefore zero. The dual middle inverse on $C^\vee$ is unrestricted, in contrast to the distinguished elliptic line. Multiple such places can produce large middle Selmers. The upper calculations alone do not address this obstruction.
