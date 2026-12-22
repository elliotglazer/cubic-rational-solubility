# A paired terminal argument using the failure of a pure second trial

This is a conditional alternative to C18/one-prime.md §3, with the same prime-value, finiteness and descent hypotheses. It uses the two actual ordered scalar points of C18/two-points.md and the terminal transfer of C18/one-prime.md §§1–2. It addresses the case where a pure second-letter trial fails at several coupled sites. In particular the formula below does not need any higher Frobenius reading at the final negative prime, any secondary charge, or a vanishing triple linking symbol. The separate first-space construction is due to C14. All local and numerical hypotheses are specified below.

## 1. Hypotheses

Use the common signs and reduced identity metric of aone:action. Identify signs over the positive field and divide by two for transfer as in the rest of §102. Suppose the scalar groups are
$$
         A_E=\langle\alpha,\beta\rangle,\qquad
         B_E=\langle\tau,y\rangle.
$$
Take the threefold groups with the indicated independent bases
$$
\begin{split}
 B_P&=\langle t_e,G_\alpha=(0,g\alpha),\
                 F=(h,g\beta),\ H=(-y,(f-cg)\beta)\rangle,\\
 A_P&=\langle t_f,t_g,v=(0,gy),\ M=(\mu,\omega)\rangle,
 \qquad
 \mathcal U=\langle\alpha,\beta,\mu\rangle .
\end{split}                                                      \tag{1}
$$
Here $c\in\mathbf F_3$ is fixed, $\omega$ is the mixed odd plane component, and $h$ need not be scalar Kummer. The $f\beta$ row $H+cF$ has middle $-y+ch$. Impose the removability conditions of C18/one-prime.md §1 for **all** the old rows that must stay fixed. In particular require zero localizations of $y,h,\omega$ at the removed negative place $r$, and kill $y,h,\omega$ at the chosen positive prime $p$ while detecting $\tau$. Equivalently the mixed row may be taken in its transferred form provided the $\mu$ and $v$ of (1) stay literal. At the new negative place $q$ the old relevant additive characters vanish by that transfer and all unramified odd classes vanish locally.

At old places take actual lower comparisons, using $Y_v,W_v$ for the ordered $\alpha$, $Z_v$ for the ordered $y$. Require the $\beta$ gauge of aone:beta or arrange it before the terminal operation. In addition take local grade-$A$ two-letter Kummers
$$
               V_{2,v}=(\lambda k_v,g(y+\lambda Z_v)) .
$$
The $k_v$'s are odd characters. The hypotheses on their classes modulo the first pure middle are
$$
       \sum_v\operatorname{inv}_v(\alpha\cup k_v)
       =\sum_v\operatorname{inv}_v(\beta\cup k_v)=0,\qquad
       \boxed{\ \sum_v\operatorname{inv}_v(\mu\cup k_v)\ne0\ }.       \tag{2}
$$
Here $\mu\in\mathcal U$, so that the last expression is independent of the representatives of these costs. The first two equalities are automatic for costs in $G$ when $\alpha,\beta$ annihilate $G$. The key distinction is that the tuple $k$ does **not** lift to a global odd middle satisfying all these local conditions.

One intended arithmetic branch has $b(I)=0$ at all tame coupled places, and two slopes $r_v=\beta(I)/\alpha(I)$ of opposite nonzero signs. On the coupled sites $y=r_v\tau$ and $C(f\beta)=-y$, $C(g\beta)=0$. One may use $k_v=r_v^2\tau$ by C14/result.md (7). At the one active exceptional site of C29/exceptional.md §1 take $\tau=y=0,\ Y=(z_e/z_g)\beta,\ W=Z=0$, in the indicated compatible frame. Put $c=z_f/z_g$. There $C(f\beta)=c C(g\beta)$, $k_v=0$ is possible, and the local comparison is supplied by that reference. At the deep wild sites with $\beta=0$ use $y=Z=0$ and $k=0$ when compatible with the marked comparison. These are local requirements. At an additional donor killing $\alpha,\beta,y$ one may use zero trials if genuinely available. At a direct supplementary site with $\tau$ ramified and $\rho\ne0$ unramified use $y=0$, as $H$ requires. Require one such split tame site $v_0$ with $h=\sigma=\tau+\rho,\ \alpha=\beta=0$, keeping $Y=W=0$, at which $Z_{v_0}$ can be any multiple of $\tau$.

## 2. The two entries on the threefold

First consider the $B$-entry $\mathcal C_P(F,H)$, with the test in the second argument as in mixed-charge.md. All choices that follow precede the terminal operation except for global trial cochains whose existence suffices. Write $\tau'$ for the final scalar, and suppress primes over the old comparison places where it is identified with $\tau$. Choose a trial on $F$ through two letters with second coordinates $K,P,G$ in order $e,f,g$. Compare to a scalar trial on $\beta$ with second coordinate $G$. Their equations are
$$
 dG=-\tau'\cup\beta,\qquad dP=\alpha\cup h,\qquad
 dK=-\tau'\cup h+C,\quad C=-\rho\cup h .
$$
There is no first coupling from $g$ to $e$, and the first coupling from $e$ to $f$ is $-\alpha$. These cochains exist by local liftability and the degree-two injection, with $P$ already chosen over the old set. For $G$ one can even use the actual scalar continuation of $\beta$ on the terminal twist. At each place let $K_v,P_v,G_v+T_v$ be actual local second coordinates of $F$, with $G_v$ a local scalar continuation over $\beta$. Thus $T_v$ is a character, and $K_v-K,P_v-P$ are characters.

Take an old $dD=C\cup y$ by cohomological dimension. Using the genuine second scalar $Z$, reciprocity on
$$
                 (K-(\tau'h))\cup y-h\cup Z-D
$$
applies since its differential is zero, just as in mixed-charge.md (1). In the primary pairing the scalar $-c\mathcal C_E(\beta,\beta)$ is zero by alternation. The remaining expression, up to the common harmless sign, is
$$
 \boxed{\quad
 \sum_{\mathrm{old}}\operatorname{inv}_v
 \left(-(K_v-(\tau h))\cup y+h\cup Z_v+D
                   +\beta\cup(P-P_v)+c\,\beta\cup T_v\right).
 \quad}                                                          \tag{3}
$$
At the new primes all terms other than fixed unramified ones vanish in compatible sign coordinates. At $r$ the same fixed term $D$ occurs for either scalar choice because all the character inputs vanish there. Common changes of frame add equal multiples of $h,y$ to $K_v,Z_v$, with no change of $P_v,T_v$. The assigned local lifts used in (3) can be chosen independently of $Z_{v_0}$, since they are lifts of $F$ and $\beta$, whose first rows stay fixed.

Vary $Z_{v_0}$ by $b_0\tau$ for $b_0\in\mathbf F_3$. At $v_0$ the first scalar $y$ vanishes. Take the local first division to have first coordinate $b_0\tau$, and its $\lambda$-multiple for the point over $y=0$. Choose the point and divisions over $\alpha=0$ sufficiently divisible. The ordered local parameter construction of C18/two-points.md allows sufficiently small divisible translations avoiding the exceptional fibres and preserving the specified letters. The change on the threefold is the pure last shift $\lambda^2 f b_0\tau$, locally Kummer; the $V_2$ change is $\lambda g b_0\tau$, also locally Kummer. Thus $k_v,m_v$ can be kept fixed. The change in (3) is
$$
                b_0\operatorname{inv}_{v_0}(h\cup\tau)
               =b_0\operatorname{inv}_{v_0}(\rho\cup\tau),
$$
a nonzero unit times $b_0$. Fix a choice making (3) nonzero. This adjustment preserves (2) and aone:beta.

On $A$, after ordering both actual points, take the global two-letter trial $V_2^0=(0,g(y+\lambda Z))$. It is a cocycle through two letters because the entire first action on $g$ agrees with the scalar. It need not be locally Kummer. Its local second differences against $V_{2,v}$ are exactly $(-k_v,0)$. Hence its primary pairing with $M$, regardless of $\omega$, is a unit times the last expression of (2). All new sites permit $k_v=0$, by the direct comparisons of C18/one-prime.md §3. This proves the nonzero $A$-entry without computing a trial for $M$. In particular no central reading with differential $h\cup\nu$ occurs.

## 3. The final middle test uses exactly the same failure

Use the paired single-twist operation of C18/one-prime.md. This gives genuine scalar classes $\alpha,y,\tau'$, and $\beta$ is genuine by their one-dimensional parity argument with three-primary finiteness. In particular using $\beta$ on either plane at the last precision is allowed. The mixed construction does not use the invalid two-dimensional scalar inference of aone:mixed.

Take a global $m$ trial for the middle differential, soluble locally and hence globally by the degree-two injection. The $\alpha$ test is automatic by $t_f$ against the matched two-letter trial, and the $\beta$ test is aone:beta, unchanged by the terminal transfer. The remaining test is the single $\mu$ test. Before solving the final middle, add
$$
                         t\,\lambda g(y+\lambda Z)
$$
on both scalar and threefold planes. This is a genuine scalar adjustment, replacing $Y$ by $Y-t y$ and $W$ by $W-t Z$. It is made after the common twist has been chosen. On the threefold, add locally $t\lambda V_{2,v}$, which is Kummer. The required last middle targets change by $t k_v$, while their differential is unchanged. The actual two-letter threefold trial stays Selmer since $v$ is a first row. The first two tests stay zero by (2). The last varies by a nonzero unit times $t$, again by (2). Thus it has a unique solution, and middle Poitou–Tate gives a matched length-three Selmer lift. No new prime or twisting datum has been chosen at this stage.

## 4. Parity and descent

Modulo torsion the two $A$ rows pair nonsingularly. The $B$ pair $F,H$ is nonsingular by (3), while the mark is radical by the length-three lift. Thus its radical modulo torsion has dimension one. The grade-$A$ primary radical on the finite obstruction group vanishes. Consequently the finite grade-$B$ first kernel has even dimension by the adjoint parity calculation of scalar-audit.md, and its radical has dimension at most one. Since the induced alternating form has even rank, the radical is zero. Both finite groups are therefore killed by $\lambda$, and the first mark is genuine.

The obstruction image of the length-three trial can now be removed by a last shift $\lambda^2$ times a linear combination of $F,H$. Their plane projections are combinations of $f\beta,g\beta$, all of which are genuine on the scalar side. Their last middles are free for comparison. Therefore the class descends by the same exact graph argument as in aone:criterion. The proof does not assume a preferred last scalar shift or a predetermined value of its coefficient.

The use of Schinzel and three-primary finiteness, the first groups (1), the required simultaneous old comparisons and switches, and (2) are all genuine restrictions on this argument. In particular the slope example does not address an additional coupled site where $b(I)\ne0$ and $C(f\beta)=-y+cC(g\beta)$ fails.

## 5. Preferred two-row version with two active copies

There is a simpler **separate** conditional branch. Use the scalar groups of §1, the same terminal prime argument with $y$ vanishing at $r,p$, and the first-space hypotheses
$$
 \begin{gathered}
       B_P=\langle t_e,(0,g\alpha)\rangle,\qquad
       A_P=\langle t_f,t_g\rangle,\qquad
       \mathcal U=\langle\alpha,\beta,\theta_f,\theta_g\rangle,\\
       f\beta,g\beta\in\Pi,\qquad
       \alpha,\beta\ \text{annihilate both their costs},\qquad
       \det\left(\sum_v\operatorname{inv}_v
          (\theta_i\cup C(j\beta)_v)\right)_{i,j=f,g}\ne0 .
                                                               \tag{4}
 \end{gathered}
$$
Here $C$ denotes the local middle cost modulo the pure middle. In fact the determinant follows from the other conditions if the middle localization duality is in force. Otherwise a nonzero linear combination $(c_f f+c_g g)\beta$ would have all its cost tests zero. The resulting global $B_P$ lift would have plane independent of the two listed rows by independence of $\alpha,\beta$, which contradicts (4).

The graph in C14/paired-graph.md §4 realizes (4) under the ordinary hypotheses there, using two copies of one split exceptional completion with $\alpha=\rho=\tau=0$, $\beta\ne0$ unramified, and normalized rank-one inertia. Take the two actual local comparisons of C29/exceptional.md §1. In the first take $y=-(z_e/z_f)\beta\ne0$ and $Y=W=0$. In the second take $y=0,\ Y=(z_e/z_g)\beta,\ Z=W=0$. Each graph vector lies in inertia invariants and the rational inverse of Frobenius minus one there gives a Kummer tower. The copies are distinct places of the working field, so there is no equality requirement on the two local $y$'s. Only the first copy obstructs pure $gy$. The second copy supplies a projected input detected by $\beta$ on its ramified middle. With $m$ ordinary $f$-inputs and ordinary rank two on $\tau,y$, C14 uses $m-2$ missing $f$-directions and no missing $g$-direction. Thus the difference of input and missing dimensions is four. Neither a second trial on $gy$ nor a restriction on the coupled $b(I)$ is needed. The required exceptional completion, the original ramified-$\alpha$ wild and coupled inputs, the donor and degree schedule, and the simultaneous local comparisons are hypotheses. The argument at (4) applies equally to any other construction of those spaces.

Before forming the paired family, impose the $\beta$ test by the single $d=1$ auxiliary switch of aone.tex:928–973,996–1003. Choose its positive prime to read $\tau=y=1$, all additive characters and $\rho,b$ zero, possible by the independence in C14/paired-graph.md §4. Replace $\tau,y$ by $\tau+\xi,y+\xi$. On all new places use the scalar torsion for $y'$, the divided plane torsion for the required comparison and the actual middle there. The change of the primitive in the $\beta$ test is $z\cup\xi$ with $dz=\beta\cup\alpha$, so an additive $\beta,\alpha$ commutator over the old character kernel changes the test by a unit. All new $\theta_i,\alpha,\beta$ localizations vanish, and the direct lines give zero new entries of the cost matrix. Old scalar frames can be kept as in aone.tex:1040–1050. The reserved negative site stays fixed during this switch. Rename the switched characters $\tau,y$.

The paired terminal operation must order the division of the **difference** carrying $\alpha$. Merely choosing its point could leave the local $Y$'s off by unrelated multiples of $\tau$. Use the ordered torsor in C18/two-points.md. Multiplying each local parameter by a suitable $[\theta]^i$ cycles the three first divisions and rescales the pair by the common factor $d^i$. Take the norm orders only after this choice. The resulting $Y,Z$ agree, and the remaining multiple of $\tau$ in $W$ is absorbed by $t_g$ at a split place or vanishes under projection at a nonsplit place. This ordering uses the same single polynomial and prime-value hypothesis as C18/one-prime.md §2.

In the transfer C18/one-prime.md §1 all four additive tests are unchanged. At $r,p,q$ the first scalar classes $\alpha,\beta,y$ vanish after sign restriction. Use the prescribed divisible choices at $r,p$. At $q$ the scalar odd second $Y$ over zero is on the ramified line, the additive second $Z$ over zero is zero, and the plane continuation through the third letter is given by the divided kernel as in C18/one-prime.md §3. Thus the old matching and the $\beta$ gauge still apply. The $\alpha$ test is automatic as above. Both remaining tests are now free. For arbitrary $c_f,c_g$ add to the scalar and threefold planes the same term
$$
                        \lambda^2(c_f f+c_g g)\beta .
$$
The two scalar first classes are genuine by the paired-point parity step. Therefore the added scalar term is genuine. The lower two letters stay fixed, and the differential of the last middle stays fixed. At each old place the last required middle changes by
$c_f C(f\beta)+c_g C(g\beta)$ modulo the pure middle. The vector of the two extra tests changes by the matrix in (4) times the column of coefficients. The $\alpha,\beta$ tests stay zero. This gives a unique choice of both shifts paying the remaining tests, and Poitou–Tate gives the matched global last middle. No fourth test is required.

Indeed the opposite threefold first group is entirely torsion Kummer. The finite $A$-kernel is zero and hence the finite $B$-kernel has even dimension by the same adjoint parity argument. Its dimension is at most one since $t_e$ is genuine, so it too is zero. Thus the full three-primary obstruction groups vanish. The matched threefold lift is genuine with these same scalar letters and the same twist. This branch requires neither a terminal commutator nor a private primary or secondary prescription.
