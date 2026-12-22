# Exchange with an arbitrary auxiliary middle scalar

This is a conditional calculation for the residual rank-three problem after C14/single-active.md and C24/mixed-odd.md. It isolates one missing scalar secondary value. In particular forcing the first class of the auxiliary odd point to be genuine by an index calculation does not yet force the required value on a **specified** second letter.

## 1. Set-up and fourth difference

Use C14/mixed-four.md §§2–5, with its signs, its definitions $A,B,D',C_f,C_g,\eta_f,\eta_g$, the cochains $Y,Z,m$ of aone:differentials, and its conventions on local lifts, common frames, Hermitian products and the $\lambda^3$ carry. Write $\tau$ for the terminal scalar and $\sigma=\tau+\rho$ for the middle digit. Let $\psi$ be any fixed old odd character, independent of this change of $\tau$, and use the auxiliary elliptic curve $E_{\sigma_*}$ whose scalar differs from the plane scalar by the cubic unit with first digit $\psi$. Thus $\sigma_*=\tau+\psi$, with second action digit increased by $\tau\psi+\psi^2/2$. Assume
$$
 H=(h,f\delta+g\varepsilon),\qquad \delta=-\beta,\quad \varepsilon=k\beta,\quad k=\pm1
$$
is the chosen threefold first tester with fixed old odd $h$. For the initial exchange assume $h,\beta$ are auxiliary scalar first Kummers, and that we have a specified auxiliary second Selmer lift $h+\lambda R$. Thus $\partial R=-\sigma_*\cup h$. Assume the local old data for $R$ have been matched up to the same scalar frames as $m,Y,Z$. The issue of making that specified lift genuine is addressed below. At terminal sites we use the first-letter vanishings of C15/ordered-y.md, including $h,\psi$, and also $R=0$ when needed.

Write
$$
 d=\psi-\rho,\quad D=d\cup\beta+b\cup\alpha+\alpha\cup y,\qquad
 \partial\kappa=D,\qquad M=m-\kappa,\quad U=\beta+\lambda M .
$$
The primitive exists on the old set by the degree-two injection if $[\sigma_*\cup\beta]=0$ everywhere for the old scalar, by the given local middle equation. Then $\partial M=-\sigma_*\cup\beta$. This trial need not be a Kummer. For its third defect $D_U$ use the auxiliary action. Subtract this third defect in the middle of the fourth P-trial, and the ordinary scalar defects on the two planes, as in C14. With $E$ as in C14/mixed-four.md §2, put
$$
 E'=E-(\psi^2/2)\cup\beta+\psi\cup\kappa.
$$
The corrected middle is
$$
 R_e=\tau\cup\kappa-d\cup m-\alpha\cup Z-b\cup Y+E'-\tau\star D .       \tag{1}
$$
The two plane differences $R_f,R_g$ are unchanged. For (1), the lower scalar difference is $\sigma\cup m-\sigma_*\cup M=\sigma_*\cup\kappa-d\cup m$. The second scalar digit relative to the original comparison gives $-(\tau\psi+\psi^2/2)\cup\beta$, and the $\tau\psi$ term changes the pointwise product term from $-\tau\star C_0$ to $-\tau\star D$, $C_0=-\rho\cup\beta+b\cup\alpha+\alpha\cup y$. In particular the term $-d\cup m$ cannot be omitted.

## 2. Primitive for fixed $h$

Assume the following primitives exist on the old support, with the local exactness conditions below:
$$
 \partial L=-h\cup d-\delta\cup\alpha,\qquad
 \partial L_Y=-h\cup b-\delta\cup\beta,\qquad
 \partial L_Z=-h\cup\alpha.
$$
The first follows locally by subtracting $R$ from the middle of a lift of $H$, up to the displayed cup interchange. The second requires $[h\cup b]=0$ on the local groups, in particular at direct split supplementary sites. The third follows if $\alpha$ too is auxiliary scalar Kummer. These are sufficient local conditions, not assertions for all auxiliary profiles. Put $L_i=(L,L_Y,L_Z)$, $t_i=(\beta,\alpha,y)$, $M_i=(m,Y,Z)$, and use the operator $W_\tau$ of C14/mixed-four.md. Then
$$
 \begin{aligned}
 B_*&=-h\cup\kappa+\delta\cup\eta_f+\varepsilon\cup\eta_g+
                 \sum L_i\cup t_i,\\
 E_*&=h\cup E'-\delta\cup(\alpha^2\cup y-C_f)
                -\varepsilon\cup(\beta\cup y-C_g)+L\cup C_0,\\
 Q_*&=\sum L_i\cup M_i-(W_\tau h)\cup\kappa+
       (W_\tau\delta)\cup\eta_f+(W_\tau\varepsilon)\cup\eta_g+
                \sum(W_\tau L_i)\cup t_i
 \end{aligned}
$$
satisfy
$$
             h\cup R_e+\delta\cup R_f+\varepsilon\cup R_g
                   =\partial Q_*+E_*+\tau\cup B_* .                  \tag{2}
$$
Indeed $\sum \partial L_i\cup t_i=-h\cup D+\delta\cup\partial\eta_f$, and $\partial m=C_0-\tau\cup\beta$, giving exactly the weighted and unweighted cancellations of C14 §3. In particular $\partial B_*=0$. If $\partial P_*=B_*,\ \partial\Theta_*=E_*$ are arranged, the primitive for (2) is $Q_*+\Theta_*-\tau\cup P_*$.

For the auxiliary exchange use
$$
 \Psi_*=(\overline{\mathcal H}\cup U)_{\lambda^2},\qquad
 \mathcal H=h+\lambda R+\lambda^2R_3,
 \quad
 \partial\Psi_*=D_{\mathcal H}\cup\beta-h\cup D_U,
$$
with the coefficient taken after subtracting a lifted coboundary of $h\cup\beta$ as in C14 §4. The exchange uses the auxiliary scalar on **both** inputs. The original $f$ plane uses the original $y$ point. Its formal change $Z\mapsto Z+c\beta$ has obstruction $c\,b_\tau(\beta,\delta)=0$ against $\delta=-\beta$. Consequently the primitive from (2) minus $\Psi_*$, with the ordinary interchange on the scalar third defect, computes
$$
                  \mathcal O_P(P_3,H)-\mathcal O_{\sigma_*}
                                      (h+\lambda R,\beta).          \tag{3}
$$
This is the precise remaining scalar term. The two scalar third defects in the original C14 formula now refer to different curves.

## 3. Payment by $f\beta$ when $R$ is matched

Use the pure-$g$ second-letter and local unramified hypotheses of C14/single-active.md §3 with $h$ in place of the testing $y$. In particular require the extra $g$-middle cost against $h$ to vanish or use the Hermitian equivalent given there. Away from an active site the required middle shift for adding $c\lambda^2 f\beta$ is $-c h$ modulo $E_v$. At the active site include the unramified middle line in $\widetilde E_v$. Since $E_v$ here denotes a space, it is distinct from the cochain $E$ of (1). Write $H_2$ for a local second over $H$. The adjusted local coset condition replacing C14/mixed-four.md (10) is
$$
             L\equiv H_{2,e}+(d h)+(\alpha\delta)-R
                                     \pmod{\widetilde E_v^\perp}.       \tag{4a}
$$
Indeed the local variation for a pure middle change $e_v$ is
$(L-(d h)-(\alpha\delta)+R-H_{2,e})\cup e_v$. This follows from the two-letter threefold pairing $H_{2,e}-(\sigma h)+(\alpha\delta)$ and the scalar pairing $(\sigma_*h)-R$. One can check that the difference in (4) is closed by the differentials of $L,R,H_{2,e}$.

After omitting these zero variations put $X=(-c h,fc\beta-gD_v)$ with the same scalar last ambiguity $D_v$ as in C14 §3. Its local fourth correction is
$$
                    -c H^t\cup H_2+2c\beta\cup Y_\beta ,
$$
where $Y_\beta$ uses the original scalar $\tau$. The primitive change in $Q_*$ is $c(-L\cup h+L_Z\cup\beta)$. In $\Psi_*$ the first input is unchanged and the second changes by $-c\lambda h$, giving $c(-(\sigma_*h)\cup h+R\cup h)$. Subtract both corrections from the primitive change. The self-pairing rule in C14/single-active.md §3 gives exactly $c$ times
$$
 \begin{split}
 \mathcal R={}&(-L+(d h)-\alpha\beta-R)\cup h+
       (L_Z-\alpha h)\cup\beta+\sigma\cup h^2+2\alpha\cup(\beta h).
 \end{split}
$$
It is globally closed. Its first factor has differential
$$
 h\cup d-\beta\cup\alpha-d\cup h-h\cup d+
 \alpha\cup\beta+\beta\cup\alpha+\sigma_*\cup h
                      =\sigma\cup h+\alpha\cup\beta .
$$
The next has differential $\alpha\cup h$. Thus the last two terms cancel the preceding derivatives. Its local sum is zero by reciprocity. No $b_\tau(\beta,\beta)$ term arises from changing the first input of the auxiliary Hermitian cup. The separate $f$-plane self-pairing was already zero in (3). This proves the $f\beta$ adjustment has no cost in (3), conditional on the indicated old local comparison hypotheses.

## 4. Three pitfalls

* Suppose the first $h$ is genuine but the auxiliary additive primary is nondegenerate. A prescribed second Selmer lift differs from a genuine one by $\lambda\xi$ with $\xi$ in the auxiliary additive first group. In (3) its contribution is exactly $b_{\sigma_*}(\xi,\beta)$. The first-class assertion alone does not control this number. One sufficient additional assumption is that $\beta$ is primary radical and $h$ is genuine. Another is direct knowledge of this secondary value.
* Choosing instead $h=\sigma_*=\tau+\psi$ to be the moving auxiliary torsion makes the first scalar genuine with explicit letters, but now (1) contains $-\sigma_*\cup d\cup m$ upon contraction. Commuting the first two letters gives $d\cup\sigma_*\cup m$ and a pointwise correction. Writing $m=M+\kappa$ reintroduces the unresolved third defect of $U$ tested against the **fixed** $d$. Formula (2) was proved with fixed $h$, and the primitive $L$ is no longer fixed in this version.
* Choosing $\beta$ genuine instead, forcing $M$ to be its actual second, and arranging the auxiliary odd first group to be only torsion removes the global third defect of $U$. But (3) then lacks a scalar comparison with $h$, since $h$ cannot be auxiliary first Kummer. The local fourth threefold middle must be measured relative to the genuine third $N_\beta$ of $U$. The remaining unknown $N_\beta-N_{\beta,v}$ lies in the additive auxiliary scalar local image, whose cup with $h$ need not vanish at precisely the places where $h$ fails the auxiliary first condition. This would require another argument.
