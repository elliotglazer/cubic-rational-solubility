# Controlling the two third tests in the reverse-donor proposal

Use C14/fifth.md (1)–(3), C15/fifth-terminal.md, and the signed conventions of paper/aone.tex. This concerns the $d_B=2$ proposal with a pure middle row $n$ and a mixed row $H$. It proves the simultaneous controls of the two tests on an assigned length-two trial $T$ under the stated local assumptions. It does not supply the index schedule, the first graph or the other fifth-degree identities.

## 1. Conditions

Put
$$
   H=(h,-f\beta+kg\beta),\quad n=(n,0),\quad
 T=(\lambda h_0y,\ gy+\lambda(f\delta+g(Z-a\beta))),\quad
 \delta=A\alpha+B\beta.
$$
The repeated $n$ denotes the row and its odd middle. The scalar $h_0\in\mathbf F_3$ is distinct from the odd characters $h,n$, which are old and fixed. The scalar $a\ne0$ and the constant $k=z_f/z_g$ use the retained active input. The other scalar additive first rows are $\alpha,\beta,\gamma$, with $(\alpha,\beta)=0,\ (\beta,\gamma)\ne0$. The odd point $y$ is ordered. Write $\tau'$ for the scalar digit after the norm operation, $\tau$ for its old version and $\sigma=\tau+\rho$. The auxiliary scalar system of C22/auxiliary-middle.md is not required for this calculation.

Assume $H,n$ actual first rows and $T$ locally Kummer through two letters. At the active place use $h=n=y=\alpha=\tau=0,\ Z=(a-kB)\beta$, so $T=\lambda B(f-kg)\beta$ has unramified continuations. On the coupled places the required interpolation is
$$
          r^2-d^2=A+Br+h_0(r-d),\qquad d=b(I)/\tau(I).
$$
This is the condition of C15/fifth-terminal, and is not automatic when all three zero-$b(I)$ slopes occur. Require the corresponding two-letter trials everywhere else. At the new terminal places kill $h,n,\beta$ and the other indicated old elementary readings of that construction. Assume compatibility of the prescribed local letters up to the ordinary common frames.

In addition reserve two split direct places, separate from the $\gamma$ supports. There
$$
 \alpha=\beta=\gamma=y=0,\quad \rho\ne0\text{ unramified},\quad
 \tau\text{ ramified},\quad b=c_j\rho,\quad
 n=n_j\sigma,\quad h=h_j\sigma .
$$
Require $c_j+h_0\ne0$ at both, with the two columns $(n_j,h_j)^t$ independent. In the unaligned coupled problem $b,\rho$ are independent as soon as $b(I)\ne0$ on a coupled input and $\rho$ is globally nonzero: $\rho$ is identically zero there. Then one may prescribe an arbitrary $c_j$ in a direct elementary Frobenius with nonzero $\rho$ and the additive characters killed, under the usual realization hypotheses. The later $h,n$ choices are graph conditions. When $b$ is proportional to $\rho$ the same calculation requires its one coefficient to satisfy the nonvanishing condition. Other direct places, with $h=n=0$, should be reserved for the two totals of C15/fifth-terminal.md.

## 2. The two invariant sums

Use a local three-letter actual continuation of $T$, and denote the third middle by $M_v$, the third $f$-entry minus a scalar second over $\delta$ by $F_v$, and the third $g$-entry minus the scalar third over $y+\lambda Z$ plus $a$ times a scalar second over $\beta$ by $c_v$. Use local scalar Kummer continuations. Then
$$
 \begin{split}
 dM_v&=-b\cup y+\alpha\cup\delta-(\tau'+\rho)\cup h_0y,\\
 dF_v&=-(\beta-h_0\alpha)\cup y,\qquad dc_v=0 .
 \end{split}
$$
These are [mixed-control.md](mixed-control.md) (3). The additional $-a g\beta$ in the second plane changes only the matching scalar term, since the first-order off-axis entries in the $g$-column vanish. Take old global primitives
$$
       dR=-(b+h_0\rho)\cup y+\alpha\cup\delta,\qquad
       dK_f=-(\beta-h_0\alpha)\cup y .
$$
They exist by the same local equations on the old choices, $dZ=-\tau\cup y$ there, and degree-two injection. The global moving middle on the trial through three is $K_e=R+h_0 Z$. For the two coefficients of the $f,g$ corrections use arbitrary global scalar second cochains over $\delta,\beta$, with the genuine ordered continuation over $gy$.

Up to the common convention unit the two tests are
$$
 \begin{split}
 Tn&=\sum_v\operatorname{inv}_v\big\{n\cup D_v\big\},\\
 TH&=\sum_v\operatorname{inv}_v\big\{h\cup D_v
                  -\beta\cup(F_v-K_f)+k\beta\cup c_v\big\},\\
                D_v&=M_v-R_v-h_0 Z_v .                         \tag{1}
 \end{split}
$$
Indeed subtract the global trial from the local continuations on the last letter, as in mixed-control.md §2. The additional scalar comparisons against $\beta$ are the primaries of $\delta,\beta$ and of $\beta,\beta$, both zero. There is no such term for $n$. This argument uses the actual ordered $Z_v$; the $a\beta$ correction in $T$ is formal and uses no genuine $\beta$. Changing a continuation changes the raw row by a first local Kummer, annihilated by the tester. In particular no independent meaning is required for the separate middle and plane terms on the right. The common frame change by $1+c\lambda+\cdots$ contributes $ch_0 y$ to the middle, cancelled by $h_0\,\Delta Z$. The plane differences are unchanged by the parallel transports, including the scalar second over the $-a\beta$ term. At the new terminal places both testers vanish. Thus the two totals in (1) are old quantities after the usual scalar primary conditions have been fixed.

## 3. Two private variations and the Poitou–Tate condition

At either reserved place prescribe $Z_v=s_j\tau$, by ordering a scalar point locally divisible by $\lambda$ with this first division. There $T=\lambda s_j g\tau$ through two letters. Use the $s_j$-multiple of the divided $g$-torsion lift times $\lambda$; its third middle is $s_j b$. This follows by expanding the normalized action, with zero first $g$-column and second $e,g$ entry $b$. The scalar torsion itself has no $e$-coordinate. In particular a compatible initial mark is available there using $\lambda^2 s_j f\tau$ with its actual pure first row and zero last middle, since $\alpha=0$. We obtain
$$
 \Delta\binom{Tn}{TH}
    =s_j(c_j+h_0)\operatorname{inv}_v(\tau\cup\rho)
                                       \binom{n_j}{h_j}.          \tag{2}
$$
Here $\sigma\cup(c_j\rho-h_0\tau)$ has invariant $(c_j+h_0)\operatorname{inv}(\tau\cup\rho)$. The latter common invariant is nonzero by unramified versus ramified duality. Thus the two choices give both zeros. They do not change either test against $G_\gamma$, as $\gamma$ vanishes there. They do not change the separate $\beta$-gauge, as $\alpha=\beta=y=0$. Make these choices after the old $y$-switches, and before the final two direct totals and the old primitive congruences of the fifth comparison. Direct changes of $Z$ for those two totals at places with $h=n=\alpha=\beta=0$ leave (1) unchanged. The nonzero $T,G_\gamma$ term coming from $-a(\beta,\gamma)$ is a separate contribution.

There is an extra dual condition in C14/fifth (3) when the graph has $J\cap\widetilde E=\langle n\rangle$ instead of zero. It is exactly $Tn=0$. Indeed $L$ there has
$$
 dL=-y\cup(b+h_0\rho)+\delta\cup\alpha .
$$
The factor paired against the local middle variation is
$$
  L+M_v-(by)+(\alpha\delta)-h_0(\rho y)-h_0 Z_v
                         =D_v+\chi,\qquad
  \chi=L+R-((b+h_0\rho)y)+(\alpha\delta).
$$
The parenthesized products are pointwise. The two differential formulas give $d\chi=0$. Its cup with global $n$ sums to zero by reciprocity. Thus the only extra dual reading is the first line of (1), already set to zero by (2). This justifies imposing the $L$ cosets after the two variations when the stated enlarged intersection holds. The other orthogonality and exactness requirements of the fifth comparison remain separate.

In particular these choices do not consume the free terminal pair of odd readings on $h,n$ used for a possible nonzero $H,n$ primary. They also require no terminal commutator involving the ordered $y$. The resulting fifth target itself may have changed; it must be evaluated with the final old choices before the last commutator.
