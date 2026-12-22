# Corrected one-radical construction in §102

This is the scalar-safe replacement for index-zero.md in the branch with vanishing $N_\beta$. It uses the first-space choices discussed with C14, extending aone:criterion to either coupled rank, middle-corrected local trials and a possible forced $f$-axis row over $\beta$. No genuineness of either $\beta$ or $\gamma$ is assumed or concluded. The construction remains conditional on the first-space, local, finiteness, prime theorem and descent inputs. Neither the index-zero claim nor the scalar inference in aone:mixed is used.

## 1. Hypotheses

Retain aone:action, aone:compare, the original graph identifications, independent additive $\alpha,\beta,\gamma$, odd scalar $y$, the actual local comparisons through four letters, scalar split pivots and detection, the pure inclusions $gD_v\subset L_v,\ gD_v^\perp\subset L_v^\perp$, and the finiteness, prime and descent hypotheses of aone:criterion. Write $G_\delta=(0,g\delta),\ t_f,t_g,t_e,v_*=(0,gy)$ as there. Use $d_E=1,\ d_B\le0$ even. Write $d=2-q$ for $q=1,2$, and $\epsilon\in\{0,1\}$. Assume the following *actual* first spaces before adding private pairs, with independent generators:
$$
\begin{split}
 A_E&=\langle\alpha,\beta,\gamma\rangle,& B_E&=\langle\tau,y\rangle,\\
 B_P&=\langle t_e,G_\alpha,G_\beta,G_\gamma,\
        (n_i^0,0)_{1\le i\le d},\ F\text{ if }\epsilon=1\rangle,\\
 A_P&=\langle t_f,t_g,v_*,\
        (C\alpha+D\beta,f E y)_{(C,D,E)\in\mathscr S},\
                                (\mu_i^0,0)_{1\le i\le m}\rangle .
\end{split}
$$
Here $\mathscr S$ is a basis of a subspace of dimension at most $1+d$, and $|\mathscr S|+m=1+d+\epsilon-d_B$. The optional $F=(0,f\delta_0)$ has $\delta_0=\beta+c_0\alpha$. A middle proportional to $\sigma=\tau+\rho$ is removed by subtracting $t_e$, and any pure $n_i^0$ by subtracting those rows. Require the $\mu_i^0$ independent modulo $A_E$, and $\mathcal U\cap A_E=\langle\alpha,\beta\rangle$. At split sites with $\alpha=y=0$ require that every $\mu\in\mathcal U$ annihilate the local $\beta$, as in index-zero.md §7. The old $n_i^0$ may be required to have the direct-sum support of aone:criterion away from all three scalar additive characters and $y$.

For $\delta=\beta,\gamma$ require only a **local** Kummer trial
$$
        (\lambda k_{\delta,v},\ g(\delta+\lambda Y_{\delta,v})),
        \qquad k_{\delta,v}\in E_{0,v}^\perp,
$$
where $Y_{\delta,v}$ is scalar Kummer through the second letter. There is no hypothesis of a pure two-letter lift on $g\alpha$. Use
$$
       \mathcal V_2=(\lambda\nu,\
                  g(y+\lambda Z)+\lambda f\delta_1),\qquad
       \delta_1\in\langle\alpha,\beta\rangle
$$
as in index-zero.md §7, requiring its prescribed local lifts, with $\nu$ zero or an independent global odd character. Require $\tau,\rho,y,b,n_i^0$, and $\nu$ if present, independent and the $G$-conditions there. In the dependent version below use $b=t\rho$ and $\nu'=\nu+t y$ instead, with the indicated changes in dependent.md §§1–3. Assume aone:four for $\beta,\gamma$ and aone:vthird for $\beta,\gamma$ computed with the **corrected** $\mathcal V_2$. The latter tests are denoted $N_\beta,N_\gamma$.

The temporary selection of $\gamma$ in result.md §§3–4 also works here with opposite paired copies of just one coupled slope and the corrected local trials, provided $C(f\gamma)$ is independent modulo $\sigma,C(f\beta)$ and the correction costs used in the graph. Indeed the opposite pairs isolate its nonzero coordinates independently of the old equal readings. The local $k_{\gamma,v}$ on a coupled pair is the corresponding multiple of the ramified cost from C14 §4. On the private direct pairs use $b=0$ in the independent case. In the dependent case with $b=t\rho$, the local $\gamma_v=\theta\tau$ has middle correction $k_{\gamma,v}=-t\theta\tau$ modulo the middle line. To satisfy $k_{\gamma,v}\in E_{0,v}^\perp$ **use instead the actual torsion correction $\theta b$ only if it is orthogonal to $E_{0,v}$**. In general this local orthogonality fails there, and the dependent version requires a separate provision as discussed in §5. All $\gamma$ tests must be fixed using the corrected $\mathcal V_2$ local data prior to kernel selection. The three candidates and two linear functionals then suffice exactly as in result.md §3 and C14 enlargement.md §2. The $\beta$ fourth test is supplied by result.md §1 under its tangent hypotheses. Its third test remains an input.

## 2. The scalar step and the marked gauges

Pay the $\beta$ gauge by the auxiliary switch of result.md §4: use at $p$ the independent $\beta\wedge\alpha$ reading and set the $\beta\wedge\gamma$ primitive $a_\gamma(p)=0$. Require vanishing of all the designated odd rows other than $\tau,y$ at $p$. At later switches with zero $y$ this extra primitive restriction is unnecessary. At those with nonzero $y$, impose the same zero. All such operations take place before the terminal norm operation.

Take $j=1+d+\epsilon$ private pairs, using the old $\gamma$ among the additive characters killed on the pairs. Denote their rows by $(\mu_i,0)$ and $n_i$. The old $\mu_i^0$ are also zero there. At the terminal operation order $y$, kill all the middle-only old odd rows and $\nu$ at $p$, and use the same additive controls as in aone:criterion. Prescribe the scalar primary entries
$$
             (\alpha,\beta)=(\alpha,\gamma)=0,\qquad
                             (\beta,\gamma)\ne0.
$$
The first scalar kernel on $\mathrm{Sha}_B$ is zero by the torsion and ordered point. The primary radical on $A_E$ has dimension **one**. By the parity argument in scalar-audit.md this proves that $\alpha$ is genuine. Thus the actual $Y,W$ are available, as are $y,Z$ from the ordered point. No higher scalar letter above $\beta$ or $\gamma$ is required for this step.

Use aone:gauge exactly as at lines 365–487 of aone.tex. The annihilation at $\alpha=y=0$ and the condition on $\mathcal U\cap A_E$ are precisely what is needed there, independently of $u_*$. Only the actual scalar first class $\alpha$ and the ordered point are used to realize the marked $P_3$ with its prescribed lower letters and $Y=Z=0$ at the private pairs. At newly introduced sites the hypotheses persist by frozen:split. Thus the mark is in the primary radical with a three-letter lift, and $v_*$ is in the primary radical by its corrected $\mathcal V_2$.

## 3. Primary forms and secondary charge

The $G_\beta,G_\gamma$ primary block is the scalar block times $G_{gg}$, by the same subtraction as aone:criterion. The only extra local terms are middle costs, pairing to zero with both pure $g$ rows. They also pair to zero against the $n_i^0,n_i$ by $E_0^\perp$, and against the pure $F$ when present. No global lift through two letters locally Kummer on these two $g$ rows is being asserted: the trial on $g$ takes a global scalar primitive by degree-two injection, and uses the local lifts only for computing the defects. Thus this nonsingular block is already orthogonal to the remaining $F,n$ block.

On $A_P$, pair each triple with a different private $\mu_i$ by the differences of
$$
 dR_{CDE}=-C\rho\cup\alpha-D b\cup\alpha+(E-D)\alpha\cup y .
$$
These readings are independent by index-zero.md §7; in the dependent case require injectivity of $\mathscr L$ there as in dependent.md §1. Require the readings against all remaining new private rows to vanish. The total number of old and new private additive rows, after using $|\mathscr S|$ to pair the triples, is
$$
             m+j-|\mathscr S|
               =2(1+d+\epsilon-|\mathscr S|)-d_B,
$$
even and nonnegative. They are independent modulo $A_E$. Use terminal commutators on the private additive characters to set the private-private form nonsingular on this remaining list, zero against those already paired to triples. Then the $A$-radical modulo torsion is $v_*$ alone, regardless of the unspecified triple versus old private entries. Indeed pairing a radical vector against the dedicated new private rows first kills the triple components, then the nonsingular remaining block kills its coordinates, and finally testing against the triples kills the dedicated rows.

Write $N=\langle n_i^0,n_i\rangle$. If $\epsilon=0$, $N$ has odd dimension $1+2d$; use its freely variable odd-odd primary entries to give it radical $n_1$. If $\epsilon=1$, $N$ has even dimension $2+2d$. As in index-zero.md §5 arrange $\ell_1=(F,n_1)=0,\ \ell_2=(F,n_2)\ne0$ by the private primitive $dL=\alpha\cup\beta$, and choose a nonsingular alternating form on $N$ with first row $-\ell/a$. This gives radical $W=F+a n_1$, where $a\ne0$. In the first case denote $W=n_1$. All odd-odd primary adjustments kill $y,\nu$ and the additive data, so they preserve every lower gauge. The $B$-radical modulo torsion is $\langle G_\alpha,W\rangle$.

We justify the secondary entry of $\mathcal V_2$ against $W$ without assuming $\beta$ genuine. The third middle uses
$$
 dK_y=-b\cup y+\alpha\cup\delta_1-\sigma\cup\nu .
$$
If $\nu=0$ set its first private difference nonzero by the $b\wedge y$ reading. If $\nu$ is independent prescribe the total entry against $W$ by the terminal $\nu,n_1$ commutator as in index-zero.md §7. When $F$ is present, the third $f$ trial includes a primitive for the scalar second letter over $\delta_1$ and the fixed extra primitive
$$
                  d(G_{ff}K_f)=-\beta\cup y+\alpha\cup\nu .
$$
The scalar second letter need **only** solve its cochain equation, possible by local solubility and degree-two injection. Its scalar defect terms against $F$ sum to the scalar primary pairing $(\delta_1,\delta_0)$ times the metric. This vanishes because $\delta_1,\delta_0\in\langle\alpha,\beta\rangle$ and $(\alpha,\beta)=0$. Hence the remaining entry against $F$, when $\nu=0$, is fixed before the terminal operation, by the old comparisons and the prescribed local scalar second letters. Choose $a\ne0$ making its sum with $a$ times the nonzero first private difference nonzero, exactly as in index-zero.md §5. This proves that the required secondary entry against $W$ can be made nonzero. In the dependent version use the effective primitives and auxiliary switch of dependent.md §§2–3, including zero readings of $a_\gamma$ on the switches where $y$ changes.

## 4. Genuine adjustment with a possible $f\beta$ term

The secondary form has one nonzero entry, with the mark in its kernel by construction. The parity argument of middleprobe.tex gives a genuine first mark and $\lambda^2 D_A=\lambda^2 D_B=0$ on the threefold. The image of $W$ spans $\lambda D_A$. Add a multiple of $\lambda\mathcal V_2$ to $P_3$ to kill the test against $W$, so that its image is now in the first kernel on $B$.

As in aone:criterion the initial tests of $P_3$ against $G_\beta,G_\gamma$ are aone:four. For local independence of the higher letters use the local lift with middle $k_{\delta,v}$. The additional term is a multiple of $k_{\delta,v}\cup\Delta m_v$, zero by $\Delta m_v\in E_{0,v}$; see index-zero.md §7. The common frames add multiples of the mark, annihilated by the chosen cocycle. The subsequent $\lambda\mathcal V_2$ adjustment changes these tests by multiples of $N_\beta,N_\gamma$, both assumed zero. The additional $f$ primitive and middle have zero pairing with the $g$ test, so the third $g$-difference definition still applies. Thus the resulting image lies in the primary radical on $\mathrm{Sha}_B$, generated by $W$. Subtract the corresponding multiple of $\lambda^2 W$ to make the threefold class genuine.

There is one final scalar issue. The adjustment required on the scalar plane has the form
$$
                 \lambda c\,g(y+\lambda Z)
                        +\lambda^2 f(c_1\alpha+c_2\beta).
$$
The first and the $\alpha$ portions are genuine. Omit the $\beta$ portion from the scalar correction. This is legitimate because the difference of the two plane projections at order two encodes $G^{-1}\eta_d$, and the change of bottom representative by $G_{ff}c_2f\beta$, up to sign, is a coboundary of a constant top $g$ vector. Indeed $Dg=-f\beta$ and $-\alpha f^tg=0$ in aone:action. Thus it changes neither the first mark nor its middle or top projections. The exact graph recombination for the cohomology class of the mark, rather than for one rigid representative, gives the same descent. This is the observation of C14 that permits the forced $F$ row and $\delta_1$ with a $\beta$-component simultaneously.

## 5. Scope

For independent $b,\rho$ all the arithmetic switches just used preserve the two fixed tests. When $b=t\rho$ and $\epsilon=0$, it is unnecessary to control $\ell_1$ and the switch of dependent.md §3 still supplies $N_1$. If $\nu'=0$ and $\delta_1$ has nonzero $\beta$-coefficient, use the private $\alpha,\beta$ reading directly instead. When $\epsilon=1$, first remove that coefficient using $\lambda F$; $(F,G_\beta)=(F,G_\gamma)=0$, so the two vanishing tests persist. In both cases the $\gamma$ support with $E$-detection and the local middle orthogonality remain genuine conditions. In particular for $b=t\rho\ne0$ an arbitrary $\gamma$ with $\gamma_v$ on a supplementary $\tau$ line and $\rho_v\ne0$ cannot be claimed to have a middle correction annihilating $\sigma_v$.

The case $N_\beta\ne0$ is not settled here: the required $\lambda\mathcal V_2$ adjustment would change the first-kernel test against $G_\beta$. The scalar-safe argument does not establish that the corresponding $g\gamma$ adjustment is allowed. This is independent of the successful abstract rank checks for index-zero.md.

## 6. Removing the dependent $\gamma$-support caveat

The restriction $k_{\gamma,v}\in E_{0,v}^\perp$ in §1 can be weakened in the dependent case to
$$
               k_{\gamma,v}+t\gamma_v\in E_{0,v}^\perp.
$$
Require $\gamma$ zero on the old $n_i^0$ supports, as arranged there. The weakened condition is sufficient on the direct pair used to detect $\gamma$ on $E_0$. Indeed if $\gamma_v=\theta\tau_v$, then $k_{\gamma,v}=\theta b_v$ and their indicated sum is $t\theta\sigma_v$. On the coupled pairs $E_{0,v}=0$, on the temporary switch sites $b=\rho=0$, and elsewhere the zero choice applies. Its role in the primary computation was only orthogonality to the $n$ rows, which still holds by disjoint support. For the independent case or $t=0$, use the original argument.

For $t\ne0$ use the following extra control in the auxiliary switch paying the $\beta$ gauge. It allows the fourth condition on $\gamma$ to be imposed on the **actual** $P_3$ and no longer requires the fourth sum on the initial $\gamma$ data to vanish. Put $d z_\gamma=\gamma\cup\beta$, $d\Theta_\gamma=\gamma\cup C_0$, as in aone:gauge, and define $B_\gamma$ as the sum of its old local invariant expressions with $\mu=\gamma,\ a=b'=0$, using the assigned $m_v$. These cochains exist by local scalar duality and cohomological dimension. Although $\gamma\notin\mathcal U$, this expression is still closed; the condition defining $\mathcal U$ concerns only its invariance under changing $m_v$ by $E_{0,v}$. Comparing the assigned and actual global expressions by reciprocity gives
$$
 \sum_{\mathrm{old}}\operatorname{inv}_v(\gamma_v\cup\Delta m_v)
       = -B_\gamma - \sum_{\mathrm{terminal}}
                           \operatorname{inv}_v(z_\gamma\cup\tau').
$$
Here $\Delta m_v$ is actual minus assigned after common frames. Frame changes have zero effect on the whole sum because the change is locally a multiple of $dz_\gamma$. At terminal sites $\gamma=0$ and the only possible term is as displayed.

In the local fourth comparison of §4 the term left over from the $k_\gamma$ correction is a fixed unit times $-t\sum\operatorname{inv}_v(\gamma_v\cup\Delta m_v)$, by the weakened orthogonality. Thus the desired fourth value is the initial fourth sum plus a nonzero fixed multiple of $B_\gamma$ and the indicated terminal readings. The terminal readings are already determined once the scalar primary $(\beta,\gamma)$ is prescribed to equal, say, one. Indeed gen:change on that primary entry uses exactly the same primitive $z_\gamma$ up to sign, evaluated against the new ramification; $\tau$ is unramified there. The readings at $o$ are zero.

To vary $B_\gamma$ independently, use at the first auxiliary switch with $y\mapsto y+\xi$ a primitive $dZ_\gamma^*=\gamma\cup\alpha$. The change of $C_0$ is $\alpha\cup\xi$ and one may change $\Theta_\gamma$ by $Z_\gamma^*\cup\xi$. The term from $z_\gamma$ can be set zero by the $\gamma,\beta$ commutator, also keeping $a_\gamma=0$ at the new representatives by taking $a_\gamma=z_\gamma+(\beta\gamma)$ with the appropriate sign convention ($d(\beta\gamma)=-\beta\cup\gamma-\gamma\cup\beta$). The terms involving $\gamma$ vanish on all new sites. The old terms are unchanged after compatible identifications; the extra $\alpha$ multiple for nonsplit odd coboundaries pairs trivially with the additive $\gamma$. Thus the $\gamma,\alpha$ commutator at $p$ gives a completely free $B_\gamma$ shift. It preserves the scalar primary $(\beta,\gamma)$, the initial fourth sum, the already chosen $\beta,\alpha$ reading, and the private $\mu_i,\alpha$ controls of dependent.md §3. The scalar primary $(\alpha,\gamma)$ is set later, and its terminal commutator does not change the total $z_\gamma$ readings. All three additive factors are independent. The extra choices therefore impose the actual fourth test exactly. Subsequent private pairs have $y=\alpha=\beta=\gamma=0$ and unramified old primitives. If the $N_1$ switch is also needed, perform that switch first and use the last $y$-changing auxiliary switch for the present control.

This calculation leaves $N_\beta=0$ as an input, and uses $N_\gamma=0$ from candidate selection. It does not presume any fourth-letter value on an as-yet unrealized terminal twist.
