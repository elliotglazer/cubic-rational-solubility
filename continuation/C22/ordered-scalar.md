# Full second matching under an ordered odd norm

Use the signed order-nine notation of paper/aone.tex, lines 225–500. This argument replaces only the simultaneous scalar and middle gauges. It removes the two pivots, the lift through an auxiliary odd character, and the local vanishing hypothesis on $\mu\cup\beta$ at places with $\alpha=y=0$ from **that step**. It does not remove separate uses of any of these inputs in the first graph, fourth comparisons or local Kummer calculations. The unresolved issue of fitting a third scalar letter at several defective sites is distinct.

## 1. Hypotheses and claim

Let $k$ be disjoint from $\mathbf Q(\zeta_3)$, put $K=k(\zeta_3)$, and use additive to mean the constant $\mathbf F_3$ module and odd to mean $\mu_3$. Keep the old scalar parameter $T$, digit $\tau=\kappa_3(T^\epsilon)$ for a fixed sign $\epsilon$, ordered odd first class $y$, and the ordered local points over $y$. If the scalar digit also has a fixed additive-offset-in-the-odd-module $\tau_0$, absorb its global Kummer representative into $T^\epsilon$. Require the ordered norm-plane and scalar graph hypotheses of aone:criterion, including the private auxiliary characters and the two-prime product theorem. In particular the prescribed additive and odd elementary readings at the selected primes must be possible, and the resulting additive tests for any of the scalar corrections below must be the old tests vanishing on the three new sites. This last assertion uses frozen:split with unrestricted old conditions for the dual of a literal matching requirement. All changes of local identification are via the common scalar, and we take local invariants by restriction to $K$ and division by two at nonsplit places.

Write $S_0$ for the old recording set including the scalar class-group supports. Let $A$ be all additive characters unramified off it. Suppose $\alpha,\beta\in A$ are independent, $\gamma\in A$ is a third independent scalar first class, and $\mathcal U\subseteq A$ is the additive middle test space with $\mathcal U\cap\langle\alpha,\beta,\gamma\rangle=\langle\alpha,\beta\rangle$. Use
$$
 \partial Y=-\tau\cup\alpha,\qquad
 \partial m=C_0-\tau\cup\beta,\qquad
 C_0=-\rho\cup\beta+b\cup\alpha+\alpha\cup y .
$$
Assume local old choices $Y_v,m_v$ with these equations, the $Y_v$ genuine local Kummers over $\alpha$, and $\beta$ locally a scalar first Kummer. Consequently $C_0$ admits a global old primitive $\kappa$ by the scalar degree-two injection. Take dual middle subspace $\mathcal U_0\subset\mathcal U$ comprising representatives of the required independent tests modulo $\alpha,\beta$. Omitting a test to be paid by a later adjustment is allowed.

One can require on **one ordered terminal scalar**
$$
 \begin{array}{ll}
 \partial Y'=-\tau'\cup\alpha,&
                   Y'_v=Y_v-c_v\alpha \quad(v\in S_0),\\
 \partial m'=C_0-\tau'\cup\beta,&
 \displaystyle\sum_{v\in S_0}\operatorname{inv}_v
       ((m'_v-m_v+c_v\beta)\cup \mu)=0\quad(\mu\in\mathcal U_0),\\
 b_E(\beta,\gamma)=1.&
 \end{array}                                                    \tag{1}
$$
The first equality of old cochains is on the positive local group. The frame has been oriented by $\psi=\tau'-\tau=\partial c_v$ locally, with $-c_v$ the scalar-unit coefficient on the identification. This is the opposite of the local letter $c$ in aone:gauge. At the new places one can prescribe any required cosets modulo the scalar or middle graphs. At additional good sites the letters must be unramified. The $Y'$ equation automatically forces the two other scalar primary entries involving $\alpha$ to vanish. The self-test for $m'$ against $\beta$ still requires aone:beta. The $\alpha$ test is automatic by the torsion comparison when the actual last plane is admissible as in aone:criterion lines 468–475. More generally one must check any relations among the alternating tensors in the application. No assertion about the actual third letter is implicit here.

## 2. Absolute and compact equations

Use the uniform notation $x=\alpha,\beta$, $A_{x,v}=Y_v,m_v-\kappa_v$ respectively, so $\partial A_{x,v}=-\tau\cup x$. For any selected twist write $A'_x$ for an absolute global trial satisfying $\partial A'_x=-\tau'\cup x$, possible by the local equations, vanishing of $x$ at the three new places and the scalar injection. For $x=\beta$ the trial $m'=\kappa+A'_\beta$ has the required differential. By scalar Poitou–Tate the obstructions to the old matches are the totals
$$
 e(x,z)=\sum_{\rm old}\operatorname{inv}_v
   \big(A'_x\cup z-A_{x,v}\cup z+c_v\cup (x\cup z)\big),          \tag{2}
$$
with $z\in A$ for the literal first requirement of (1), and the required $\mu$'s for the second. All duals vanish on the three new decomposition groups by the scalar graph hypothesis. The absolute trial may be chosen on the support of all the data. If the support is enlarged after fixing $S_0$, impose unramified conditions on the primal and dual corrections at those additional places. There the displayed local terms may be taken unramified. In particular the enlarged test list still lies in $A$. For the scalar primary on $\beta,\gamma$ use (2) with $x=\beta,z=\gamma$ and **local scalar Kummer seconds over $\beta$** as the $A_{x,v}$, instead of the middle targets. These two kinds of $\beta$ target simply change the old constants.

The self-obstruction $e(\alpha,\alpha)$ vanishes. Indeed write $z_\alpha=-\alpha^2/2$, with $\partial z_\alpha=\alpha\cup\alpha$. For any second letter $Y_*$ over $\alpha$, $Y_*\cup\alpha-\tau'\cup z_\alpha$ is closed. Its invariant vanishes for a local Kummer by the scalar length-two self-pairing. Explicitly,
$$
 Y_*\cup\alpha-\alpha\cup Y_*-(\tau'\alpha)\cup\alpha\sim0,\qquad
 \partial(Y_*\alpha)=-Y_*\cup\alpha-\alpha\cup Y_*
                      -(\tau'\alpha)\cup\alpha-\tau'\cup\alpha^2
$$
give $2Y_*\cup\alpha+\tau'\cup\alpha^2\sim0$. Apply reciprocity to the global trial and use $\alpha=0$ at the new sites. Similarly the $\beta$ self-obstruction for the middle target is the old aone:beta total up to sign, using $\Theta_\beta=-\beta\cup\kappa$. For example the difference between the gauge on the global trial and the old frame-adjusted local gauge is $\beta\cup(m'-m_v+c_v\beta)$, giving precisely the negative of the obstruction in (2) by skew commutation of closed characters.

## 3. Elevation

For each of the finitely many required products $H=x\cup z$, choose the same large $N=3^a$, $i:\mathbf F_3\hookrightarrow\mathbf Z/N,\ i(1)=N/3$, and an ordinary cochain
$$
               \partial W_H=i(H)\quad\text{in }\mathbf Z/N .
$$
This is possible even if $H$ has no ordinary order-three primitive. Local duality identifies the transition with the power map $\mu_N(k_v)\to\mu_3(k_v)$, zero for $a$ sufficiently large at the finitely many places with a nonzero obstruction. The other local images were zero already. The global degree-two kernel is dual to the everywhere locally trivial classes of $\mu_N$, zero by Chebotarev. Indeed such a class vanishes on the kernel of the cyclotomic character, then on the cyclic cyclotomic quotient by testing a generator. Here we use all absolute cochains and add the finitely many supports afterward. This is the same elevation used in C22/c22rigid.tex.

Put $\widetilde\tau'=\kappa_N((T')^\epsilon)$, normalized compatibly with the old cube roots. The global two-cochain
$$
                         i(A'_x\cup z)-\widetilde\tau'\cup W_H
$$
is closed, where $i$ on odd coefficients is the inclusion into $\mu_N$. Reciprocity gives (2) as
$$
 \sum_{\rm old}\operatorname{inv}_v
 \left(\widetilde\tau'\cup W_H+
              i(c_v\cup H-A_{x,v}\cup z)\right)
  +\sum_{\rm fresh}\operatorname{inv}_v
              (\widetilde\tau'\cup W_H).                         \tag{3}
$$
Each old parenthesis is closed. Each old invariant is fixed by sufficiently close ordered approximations of the local ratio with the specified cube root. Changing the global root by a zero-cochain $t$ adds $\partial t$ to $\widetilde\tau'$ and its reduction to $c_v$, hence the coboundary $\partial(t\cup W_H)$ to the parenthesis. Small changes of ratio with compatible local root are local $N$-th powers and give the same invariant. This argument includes old sites with $y=0$, where the second letter $Z_v$ alone need not recover the frame.

The fresh summands are the Frobenius values of $W_H$ divided by $N$, times the valuation of the Kummer input and a common reciprocity sign. In fact $x,z$ vanish there and $W_H$ is an unramified character there. Conjugation of the selected representative does not change this reading because both entries of the differential vanish on the representative.

## 4. Simultaneous prescriptions

Include all newly used supports in $S$ before the elementary Frobenius quotient, keeping unramified corrections at $S\setminus S_0$. Use all scalar groups for this larger $S$ in frozen:split. Take $o$ split completely also in the quotient of all $W_H$, then include the private $X_o,Y_o$ and take the old neighborhoods sufficiently small. Over the cubic field $L_y$ the elementary prescriptions at $p,q$ have the desired total Artin class by the sign adjustment and scalar reciprocity of aone:criterion, lines 306–338. Lift these prescriptions to the full quotient including the $W_H$ with the correct total on its entire abelianization over $L_y$. For a surjection $G\to G_0$ of these Galois groups the map $\ker(G\to G_0)\to\ker(G^{\rm ab}\to G_0^{\rm ab})$ is onto since commutators lift. For any such preliminary prescription (3) belongs to $\tfrac13\mathbf Z/\mathbf Z$ by realizability from the prime-product input and equation (2). This uses no preliminary twist as input to a subsequent twist.

On $G^+=G_{L_y}\cap G_K$ the additive characters in $A$ remain independent, since the only extra elementary condition over $K$ is $y=0$ of the other sign. For positive $s,t$ in this subgroup, one has
$$
         W_H([s,t])=i(x(t)z(s)-x(s)z(t)).
$$
This follows by evaluating the differential on $st,ts$. Such commutators preserve the elementary quotient, the private characters and the Artin prescription over $L_y$. Multiplying the $p$-representative by products of them therefore varies (3) by an arbitrary alternating functional on $\bigwedge^2 A$, up to the fixed common nonzero factor from $p$. No independence argument on an additional old cochain quotient is required when these are the only constraints. The tensors
$$
 \alpha\wedge z\quad(z\bmod\alpha),\qquad
 \beta\wedge\mu\quad(\mu\text{ a basis of }\mathcal U_0),
                        \qquad\beta\wedge\gamma
$$
are independent. Projecting away from $\alpha$ proves this first for the latter two families. Hence set all required totals in (1) simultaneously and apply the prime theorem once to the final prescriptions. Products of triple commutators still preserve all the readings here. Extra double-commutator tests must either be included in the linear independence calculation or shown compatible by reciprocity.

If $A_E=\langle\alpha,\beta,\gamma\rangle$, $B_E=\langle\tau',y\rangle$ are the resulting scalar first spaces, the ordered $y$ and torsion kill the entire odd first kernel on the finite group. The additive primary radical has dimension one by (1). The finite even-radical argument of C14/scalar-audit.md §1 then gives an actual $\alpha$ under the stated three-primary finiteness assumption. Its second letter can be the specified $Y'$, since the difference is an odd scalar first Kummer and both generators are genuine. This reasoning does not give an actual $\beta$ or $\gamma$, and gives no arbitrary choice of the third letter of $\alpha$.

## 5. Remaining test

The next check is whether the actual third letter can be fitted at two independent defective places by a further signed adjustment. At a single defective place C14/single-active.md §2 allows a last $f\beta$ residual coboundary. Equation (1) can remove the gauge prerequisites there but cannot by itself supply a second independent residual coboundary.

## 6. A completely free odd middle correction in C24's mixed comparison

Use C24/mixed-odd.md §§1–3 with an **arbitrary** odd $h$ lifting the prescribed middle cost of $-f\beta+k g\beta$, and with $h,\nu$ independent on $G^+$. No relation $h=y+b$ and no hypothesis (1) of that note are required for the change of the mixed fourth test. The separate hypotheses on the pure-$g\gamma$ tests and the local $V_2$ comparisons remain. In particular use zero $\gamma$ at the active site and sites where $b=0$ for the added direct support of $\gamma$. This removes a constraint on the first graph. It does not give a finite rank argument on the threefold.

Indeed take the character product $H_0=h\cup\nu$, written in the constant module, and elevate as in §3 to
$\partial W=i(H_0)$. Choose an old primitive
$\partial\Theta=h\cup b\cup y+h\cup\rho\cup\nu$ by cohomological dimension. For
$$
          \partial K_e=-b\cup y-\rho\cup\nu-\tau'\cup\nu
$$
one has the closed cochain in $\mu_N$
$$
 i\big(h\cup K_e+(h\tau')\cup\nu-\Theta\big)
                      -\widetilde\tau'\cup W .
$$
In fact the terms in the parenthesis give $-\tau'\cup h\cup\nu$ in the differential. Thus reciprocity replaces the middle summand $h\cup(M_v-K_e)$ in the mixed test by
$$
 i\big(h\cup M_v+(h\tau')\cup\nu-\Theta\big)
                     -\widetilde\tau'\cup W .
$$
At old places this expression is fixed by the ordered neighborhoods. In positive coordinates the common scalar-unit frame $-c_v$ sends $M_v$ to $M_v-c_v\nu$, so the variation on a change of choice of global root is the negative coboundary of $t\cup W$ with $t$ as in §3. The same computation descends at nonsplit places by restriction. At fresh places $h,\nu$ vanish and the old primitive is unramified, so only the last cup remains. Include this $W$ in the quotient before the prescriptions as in §4. The fresh reading is adjustable by a commutator of positive elements in $G^+$ dual to $h,\nu$, both killing all old additive characters and the private characters. It changes neither (1) of this note nor the abelian Artin class, with a nonzero coefficient by §4. One must check independence from any additional odd-odd controlled pairings, by the corresponding alternating tensors. With none of those tensors involving this pair the mixed-test change can be made nonzero.

The finite issue in this particular branch is real. A primary radical of dimension one on each of the two threefold sides permits the length-four finite model with $D_A=D_B=(\mathbf Z/9)^2,\ \lambda_A=\operatorname{diag}(1,-3),\ \lambda_B=\operatorname{diag}(-3,1)$, with the determinant forms. A mixed-test correction only against a primary-nondegenerate pair does not exclude that model.
