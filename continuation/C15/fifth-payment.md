# Changing the final scalar letter at a deep exceptional place

This supplements C14/fifth.md §§3, 4, 6 and C15/fifth-terminal.md. It concerns the conditional first groups (4) of C14/fifth.md, with the ordinary scalar and fourth comparison hypotheses in those notes. It also isolates why an unramified local calculation at one place is legitimate here. Only the final corrected trial is claimed to belong to the actual threefold Selmer group.

## 1. Notation and the one local change

Write $P_j=P/\lambda^jP$ over the sign field, using the two grades of the original paper upon descent. Use
$$
 G_\beta=g\beta,\quad \Gamma=g\gamma,\quad
 T=(\lambda h y,\ gy+\lambda(f\delta+g(Z-a\beta))),\quad
 S=T+a\lambda G_\beta,\quad \delta=A\alpha+B\beta ,
$$
where $a\ne0$, the other coefficients are constants, and the ordered second $Z$ is actual. Thus $T$ is the genuine length-two **Selmer** trial of C14/fifth.md, without any assertion of a global point over it. Let $v_*$ be the single active split tame place, of normalized toric depth $n\ge5$, with
$$
       \tau=\rho=\alpha=y=\gamma=0,\qquad
       \beta\ne0,\quad Z=(a-kB)\beta,\quad k=z_f/z_g.
$$
Here $\beta$ is unramified. Both $G_\beta$ and $S$ are unramified, but neither is required to be a local Kummer. We require $G_\beta$ to be a pure first Kummer *off* $v_*$. At $v_*$ the scalar is unramified with $\pi=1$. By C29/toric-lifts.md (1)–(2), $T$ there is the unramified vector $\lambda B(f-kg)\beta$, admitting unramified actual Kummer continuations through every order. Indeed one lifts its Frobenius reading into the kernel of $\ell$ by adjusting higher middle digits and takes inertia zero. The tester $\Gamma$ vanishes.

Let $P_3^{\rm fin}$ be the trial obtained after the last middle correction. At $v_*$ the difference between the actual $W$ and its assigned value is unramified. The middle test on $C(g\beta)$ is reserved. Add $c\lambda S$ to the initial trial on the threefold, and the matching genuine scalar correction on the plane. Off $v_*$ this change is locally Kummer. At $v_*$, $\lambda T$ is locally Kummer and $a\lambda^2G_\beta$ has a nonzero reading at the reserved test. Thus a unique $c$ pays that reading. The other middle tests do not see the unramified line there. The last global middle can then be obtained by the indicated Poitou–Tate calculation. At $v_*$ it is unramified since $E_{v_*}=0$ and the chosen local middle is unramified. All the prescribed unramified actual threefold first three letters lift unramified through five there, again by (2) of C29/toric-lifts, taking the higher middle digits to put the Frobenius reading in $\ker\ell$.

Put
$$
                        X=P_3^{\rm fin}-c\lambda S.
$$
It has the initial comparison plane, with the actual scalar letters used before the correction, and the initial middle equation. Off $v_*$ it is locally Kummer. At $v_*$ it is unramified through three and its last middle difference is in the unramified line. Use all unramified classes at this one site as a temporary condition at orders $1,\ldots,5$. This is permissible for the calculation since inertia is trivial through five, unramified one-cocycles lift unramified to each needed order by lifting their Frobenius readings, and any cup of two unramified classes of total precision at most five has zero invariant. The last assertion follows by inflation from the residue group of three-cohomological dimension one. We use unramified continuations at this place for every local term. For $P_3^{\rm fin},T,\Gamma$ these can be taken to be actual continuations. Consequently a sum computed on these three actual inputs agrees with its ordinary compact pairing. This argument uses neither finiteness nor a global duality statement for modified Selmer groups.

In the primitive calculation for $X$ against $T$, the active changes $d,D$ of C14/fifth.md (3) are unramified. The local $L$ congruence on the enlarged $E$ makes the coefficient of $d$ annihilate that line, and the third $g$ difference is unramified as well. Thus that variation still has zero invariant. In the fourth calculation for $X$ against $\Gamma$, the active tester is zero, so the higher-letter changes cost nothing. Any fixed global primitive contribution at the active place must still be included in the initial total.

## 2. A finite-precision interchange

The following argument exchanges $G_\beta$ against $T$ without treating $G_\beta$ as a class in an actual Tate–Shafarevich group. Use the compact support formula of paper/jet.tex, Lemma jet:cone and the isogeny calculation at lines 178–181, over the sign field. For clarity let $e$ be the integral Weil form in the chosen self-dual normalization. Equivalently clear the fixed prime-to-three factors. Use
$$
                e_m(u,v)=e(u,\lambda^{-m}v)\bmod\mathbf Z_3(1)
$$
on $P_m$; write cups with these pairings in the indicated order. The adjoint of $\lambda$ is $-\lambda$, so powers in the first and second slots lower the subscript with signs $(-1)^j$ and $1$, respectively. Restriction and descent multiply the invariant by a unit. Overall sign changes do not affect vanishing.

Let $X_1=G_\beta$ and $Y_2=T$. Lift $X_1$ arbitrarily to a global cochain $\widetilde X$ through three and $Y_2$ to a global **cocycle** $\widetilde Y$ through three. The latter exists without matching local third letters. Explicitly use the genuine third over the ordered $y$, the scalar second cochains over $\delta,\beta$, and the old primitives $R,K_f$ of C29/fifth-control.md §2, with middle $R+hZ$. Write
$$
 d\widetilde X=\lambda C,\qquad
 X_v^+=\widetilde X+\lambda u_v,\qquad
 Y_v^+=\widetilde Y+\lambda^2 w_v
$$
for local cocycle lifts, actual off $v_*$ and unramified there. Then
$-e_3(\widetilde Y\cup\widetilde X)$ is a primitive of $e_2(Y_2\cup C)$. Subtracting $e_2(Y_2\cup u_v)$ gives the compact class
$$
  -e_3(Y_v^+\cup X_v^+)+e_1(w_v\cup X_1).
$$
Indeed the mixed last terms pair to zero because their powers of $\lambda$ add to three. The first term has invariant zero by local Kummer orthogonality off the designated place and unramified orthogonality there. The second term is exactly the reverse obstruction using the lift of $T$ through three, up to the harmless convention sign. This also computes the obstruction against $T$ of $\lambda^2G_\beta$ at length three. Multiply the global and local cochains over $G_\beta$ by $\lambda^2$ and use precision five. Their defects divided by $\lambda^3$ and their differences divided by $\lambda^3$ are exactly the previous $C,u_v$.

## 3. The two pairings of the formal payment

Normalize the $g$-metric to one modulo $\lambda$ as in C14/fifth.md. For $u=\beta,\gamma$ let $N_u$ denote the sum of the third $g$-differences paired with $u$. Subtract the genuine scalar third over $y+\lambda Z$ and also subtract the matching scalar second for $-a\beta$, as in C29/fifth-control.md. Use local Kummer continuations, unramified at $v_*$. The third test of $T$ against $gu$, including the virtual case $u=\beta$, is
$$
                        N_u-a\,\mathcal C_E(\beta,u) .          \tag{1}
$$
This follows immediately from the global cocycle lift in §2. Its last $g$ coefficient has no other global correction, since the normalized first $g$-axis has no off-diagonal terms and the second normalized $g,g$ digit vanishes. The scalar second discrepancies for $-a\beta$ give precisely its scalar primary. The middle and $f$ corrections are not paired. The same compact convention must be used throughout (1) and the next display.

For $\Gamma$, the primary of $G_\beta$ against $\Gamma$ is
$$
                             \mathcal C_E(\beta,\gamma).
$$
Here use the global pure $g$-axis trial with a scalar second cochain over $\beta$. At every off-active place with $\gamma\ne0$, require a local second lift whose $g$-reading agrees with a scalar second over $\beta$ modulo the scalar first condition. Equivalently use a pure $g$-plane second lift on $\Gamma$ agreeing on $g$, and interchange at precision two as in §2. This is the usual comparison on the support of $\gamma$ in C14/ordinary.md. At the active place $\Gamma=0$. Thus the fourth test of $\lambda S$ against $\Gamma$ is the sum of (1) for $u=\gamma$ and $a\,\mathcal C_E(\beta,\gamma)$, hence $N_\gamma$. There is no adjoint sign between the two contributions. To pass from the shorter trials to the length-three first argument, multiply by $\lambda$ and $\lambda^2$ respectively and divide both lifting defects by the same $\lambda^3$. Thus the same two lower computations result. Require $N_\gamma=0$ as in the ordinary candidate selection. In particular the nonzero secondary of $T$ against $\Gamma$ remains $-a\,\mathcal C_E(\beta,\gamma)$ before this formal change.

For $T$, the fifth test of $\lambda T$ against $T$ is zero by alternation of the actual Cassels–Tate pairing. The inclusion from two to three letters is multiplication by $\lambda$ in the lattice quotient, and has the same image on the abelian variety after division by the appropriate power of $\lambda$. By §2 the remaining fifth test of $a\lambda^2G_\beta$ against $T$ is, up to sign,
$$
                     a\big(N_\beta-a\mathcal C_E(\beta,\beta)\big).
$$
The scalar self-pairing vanishes. The stronger local $c_g$-orthogonality used in (3) of C14/fifth.md gives $N_\beta=0$ since $\beta$ belongs to the scalar first group everywhere, including the unramified line at $v_*$. Thus **both** tests of $\lambda S$ vanish. In particular the unknown $c$ makes no change to either prescribed total.

Finally $S$ has second plane $f\delta+gZ$, so the accompanying change on the scalar side uses the genuine ordered $y$ point and the genuine $\alpha$ correction. The $f\beta$ part at the last letter is a bottom coboundary as in C14/scalar-audit.md §2. No $\gamma$ or $g\beta$ correction is used at recombination. Subject to the two initial zero totals for $X$ and the first spaces of C14/fifth.md (4), the actual $P_3^{\rm fin}$ pairs trivially with both $\Gamma$ and $T$. Their images give a nonsingular pair on the threefold grade $B$ after the secondary and parity argument, as detailed in C14/fifth.md. No inference here removes the separate index, local interpolation, scalar-prime, or finiteness assumptions.
