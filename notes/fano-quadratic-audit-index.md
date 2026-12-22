# Independent algebra and Poitou–Tate checks of the quadratic tower

22 December 2026. This checks §§1–3 and §7 of fano-quadratic-tower.md as read at about 00:36 UTC. No conclusion here about §§4–6 or the realization of all needed simultaneous switch families.

## 1. Signs and the compact support obstruction

Assume \(d\ge1,\ m=d+1\). The top \(U_m=\lambda^d A/\lambda^{d+1}A\) pairs trivially with itself since \(2d\ge d+1\). Thus \(B_0(v_{01},-)\) on this top does not depend on the lift. Its differential there is \(H_{012}\), since \(C\) kills the top, so y is a cocycle.

For a cochain U with \(\partial U=k+K\) the exact differentiation of the first part of F is
\[
  \partial(BUU)=C_{01}(U_{12},U_{23})
           +B_0(k_{012}+K_{012},U_{23})
           -B_0(U_{01},k_{123}+K_{123}).
\]
Also \(\partial H=C\cup k\). Using \(U_{03}-U_{01}=U_{13}-k_{013}-K_{013}\) and dropping terms in C with a top input gives D of (1), together with precisely the extra terms in the text. The last cancellation of (2) reduces to
\[
    (H_{013}+H_{123})(K_{123}+K_{013})=
        (H_{023}+H_{012})(K_{023}+K_{012}),
\]
which holds since H is a cocycle when evaluated on the top, and K is a cocycle there. For (3) use \(h=U-V\) and \(B(h_{01},h_{12})=0\), and expand
\[
 \partial(b_{01}h_{01})=-H_{012}h_{02}
                +(b_{01}+b_{12})K_{012}-b_{01}h_{12}-b_{12}h_{01}.
\]
This gives the formulas with the signs shown.

More explicitly write \(F'=F(U)-(b_{02}-H_{012})K_{012}/2\), take \(\partial P=D\), and use compact differential \((X,z)\mapsto(\partial X,\operatorname{res}X-\partial z)\). Then
\[
  (0,F(V)-P)\equiv
       \left((K\cup y+y\cup K)/2,\quad (h\cup y-y\cup h)/2\right).
\]
Indeed subtract the differential of \((F'-P,0)\), then use (3). These are the two ordinary cup orders of the compact class \((K,h)\) and the global y, with the indicated degree sign on the local second order. They represent the usual same pairing. All choices can be made on a quotient unramified outside a finite set containing the coefficient ramification, the places above three and infinity. Restricting to such a quotient or enlarging the set does not require a simultaneous all-level unramified primitive.

## 2. Forms, lifts and the affine comparison

The extension of B in §3 can be seen explicitly using the codifferent. On a free \(\mathbf Z_3[\zeta]\)-basis of T use forms \(\operatorname{Tr}(\lambda^{-1} h(x,y))\bmod\mathbf Z_3\), with values in the target after choosing a generator of the Tate twist. Here the matrix of h is Hermitian with entries in \(\mathbf Q_3(\zeta)/\mathbf Z_3[\zeta]\). Indeed the trace dual of \(\mathbf Z_3[\zeta]\) is \(\lambda^{-1}\mathbf Z_3[\zeta]\), and \(\bar\lambda=-\lambda\). Scalar invariance supplies sesquilinearity and the alternating condition gives precisely the Hermitian condition. Lift entries and average with the conjugate transpose, since two is a unit. The form on T given by \(B(\lambda x,\lambda y)\) is divisible by three in this group of forms, and choosing the divided matrix gives \(B^+\) of level at most \(m+2\), since \(B^+(\lambda x,\lambda y)=3B^+(x,y)\). If C kills level \(m-1\) on A, \(C^+\) kills level \(m+1\) on T.

Take the corrected scalar convention in §2 directly:
\[
 b(s,g)=b(s,1)+s b(1,g)+B((1-s)a(g),-).
\]
Inserting \(b(s,1)=s\Omega-\Omega\) gives (5) with \(u(g)=b(1,g)-B^+(a(g),-)-g\Omega+\Omega\). The level test on L at \(((1,g),(s,1))\) gives \((1-s^{\chi(g)})u(g)\) of level \(\le m-1\), so u has level \(\le m\). The requirement that **the sum** in (5) have level \(\le m\) remains necessary, not merely the separate stated bounds.

With the indicated transported coefficients,
\[
  u_{gh}=u_g+g u_h+C_g(\rho_g\eta_h)
     \quad\Longrightarrow\quad
  N_{gh}=N_g+gN_h-(gC_h)\eta_g .
\]
A change to \(B^+\) of level \(m+1\), with top \(C'\), restricts to level \(m-1\) on \(A\times A\). Changing \(\Omega\) by level m with top \(\omega\), and changing u by top \(-C'\eta_g-\partial\omega(g)\), accordingly leaves y untouched. The change to \(\Delta\) is the coboundary of the map with parts \(C',-\omega\).

For clarity in the concluding two-layer statement, identify \((\lambda^m T/\lambda^{m+2}T)^*\) with \(T\chi^m/\lambda^2\) using the alternating Weil pairing on the two-step quotient. If \(\Delta\) has been killed, \(C^+\) has level \(\le m\) so
\[
      (x,z)\longmapsto B^+(x,\lambda^m z)
\]
gives an equivariant matrix \(\Pi\) on these two layers. Interchanging x and z multiplies the displayed form by \((-1)^{m+1}\), so its matrix against the alternating Weil pairing has adjoint sign \((-1)^m\). On \(\lambda^m T/\lambda^{m+2}T\) the cochain \(B^+(X,-)+\partial\Omega\) is the inflation of y from \(U_m\), because the level condition on b kills the extra layer. That inflation is multiplication by \(\lambda\) up to the fixed choice of residual identification. Thus the cohomological relation in §3 follows through two layers.

## 3. Variation of the shifted observable

The identity with R in §7 follows from
\[
 \partial[\mathbb B_0(a_{01},V_{01})]=
 \mathbb C_{01}(a_{12},V_{12})-\mathbb B_0(a_{01},V_{12})
 -\mathbb B_0(a_{12},V_{01})+\mathbb B_0(a_{01}+a_{12},k_{012})
 -\mathbb B_0(k_{012},V_{02}).
\]
The term involving \(\mathbb C_{01}(a_{12},V_{12})\) is the one to retain when taking the variation. In the shifted D of (1), perturbing by \(Y\in U_m\) changes only L applied to the final argument, because C restricted to \(A\times A\) has level at most \(m-1\). The change is \(E\cup Y\) where \(E=\mathbb C_{\rm top}\cup\eta\).

For a cocycle W and local change \(\partial r\), integration by parts gives, modulo coboundaries,
\[
\begin{aligned}
 \mathbb B_0(\partial r_{01},W_{12})&\equiv-\mathbb C_{01}(r_1,W_{12}),\\
 \mathbb B_0(W_{01},\partial r_{12})&\equiv\mathbb C_{01}(W_{12},r_2),\\
 \mathbb B_0(\partial r_{01},\partial r_{12})&\equiv-\mathbb C_{01}(r_1,\partial r_{12}).
\end{aligned}
\]
The last expression vanishes since r has valuation \(\ge m-1\) and \(\partial r\) valuation \(\ge m\), with \(2m-1\ge m+1\). At pointed places \(r\) has valuation at least m. Twice the shifted variation is
\[
   \mathbb C_{01}(a_{12},r_1+r_2)
       +\mathbb C_{01}(a_{12},r_2-r_1)=2E_{012}r_2 .
\]
This includes the case of a local invariant top r, where \(\partial r\) is zero on that level but the chosen comparison can still change.

At an ordinary scalar site take the original, untwisted good action unramified, the line group and sign split, and \(a=0\) on this subgroup. Then \(\mathbb C\) is unramified because the scalar preserves \(\mathbb B\). The variation is \(\mathbb C_{01}(W_{12},r_1)\). Both this and \(l_q\cup Y\) are cups of an unramified character and an ordinary residual character: \(r\bmod\lambda^m\) is invariant and \(W\bmod\lambda^2\) lies in \(\lambda T/\lambda^2T\). On normalized inertia, the latter reads \(-\lambda w_q\), whereas \(Y\) reads \(\lambda r\). Moving \(\lambda\) across the alternating pairing with a minus sign makes these contributions equal. Differences in the unramified reading contribute no invariant.

## 4. Poitou–Tate in a fixed finite set

Use \(G_{k,S}\) for a finite S containing every listed site, coefficient ramification and the places above three and infinity. Outside S take unramified data. The top homogeneous space at pointed places includes the **0-cochain** r satisfying \(\partial r=Y\) locally. Retaining this variable is essential. If the variation vanishes identically, setting \(Y=0\) and varying a single local invariant r gives local exactness of E at each pointed place by local duality. At split sites E is zero, and at remaining unramified sites it is exact on the procyclic quotient. For a global strict class Y in the kernel of all localizations at S, use \(Y=\partial r\) locally. The resulting value of the variation is the compact pairing of \([E]\) with the strict class. At the split ordinary sites the extra \(l_q\) cups vanish for a local coboundary. At auxiliary good sites with a possibly nonzero unramified E, the unramified local cochain and \(E r\) represent the same contribution since their difference is an unramified two-cocycle, of invariant zero. Poitou–Tate perfectness on the two strict kernels therefore gives \(z_0\) on \(G_{k,S}\) with \(\partial z_0=-E\).

Use now \(-z_0\cup Y\) as the global primitive. At pointed sites the difference is \(E r+z_0\cup\partial r=-\partial(z_0r)\). At ordinary scalar sites the coefficient for pairing with Y is \(z_0+l_q\). At auxiliary good sites choose an unramified primitive \(z_v^\circ\) with \(\partial z_v^\circ=-E\); the coefficient is the cocycle \(z_0-z_v^\circ\) modulo unramified classes. For local conditions \(L_v\) on Y, these coefficients determine elements of \(H^1(k_v,U_m^*)/L_v^\perp\). Their pairing vanishes on all admissible Y if and only if the negatives of these elements lie in the localization image of \(H^1(G_{k,S},U_m^*)\), by the usual exact sequence or directly by orthogonality of the two localization images and finite-dimensional linear algebra. Adding the resulting global cocycle to \(z_0\) gives exactly (8). No extra local condition is imposed at pointed places since \(L_v=0\) there. This also proves the converse.

## 5. Dimensions under the balanced switches

Keep the high E-data and the pointed set fixed. For a basis of the finite module of forms under consideration, and indeed for every element if convenient, include in the prechosen Frobenius data all old unramified-outside-S candidate primitives of \(-E\), **without** imposing the old local Kummer conditions yet. These form a finite set for valuation in \(U_m^*\) since the differences lie in the finite set \(Z^1(G_{k,S},U_m^*)\). The same observation applies when the finite forms have higher exponent.

At new active sites split in the line field L, the differential is zero, so the old primitive restricts to a character. In the notation of fano-jet-affine §3 the inhomogeneous continuation equation for its residues is
\[
  P_{\rm dual}(m_q)_q
     =\left(z_{\rm old}(\delta_{j(q)})
         +\mathbb C_{{\rm top},\delta_{j(q)}}(w_q,-)\right)_q.
\]
The scalar preserves the form and \(\mathbb C\) is unramified, so this is the same matrix as for a residual cocycle. For the actual templates of §§4,9 of that note it has a balanced solution. Use **exact scalar inertia** for the scalar references, so their \(\mathbb C\) is zero. At the nonscalar A references of line 3 the new centres \(w_q=w_j\) are constant on type. Thus the right side is type-constant and \(P_{\rm dual}^{-1}\) gives zero total in each type. The old localizations are unchanged. Merely knowing that the centres form a balanced array, and that the inverse sends type constants to balanced arrays, would not by itself suffice for arbitrary new templates.

For the converse remove the global sources for the residues of any new primitive. On a new split decomposition group E is zero so the remainder is unramified there, and it descends to the old quotient. More precisely, E is inflated from the old quotient. On the normal closure of the new inertia the difference cochain restricts to a cocycle. It vanishes there by the inertia equations, their conjugates via the cochain identity and normality. The old remainder is therefore one of the preselected old candidates. The same displayed matrix equation forces balance of the removed sources. Hence old local conditions also hold for the remainder. This yields a bijection for each fixed form between primitive choices before and after, preserving differences and proving dimension control for the paired allowable space, under the hypotheses just given.

When interpreting the simultaneous requirements as \(\mathbf F_3\)-linear equations, remember that high-level pure forms can initially give invariants of higher exponent. The changes under top homogeneous variations are killed by three. If all lower pure requirements have been solved, then \(3\mathbb C\) has level at most \(m-1\), so the pure invariant of \(3\mathbb B\) already vanishes provided the induction includes this lower form and the same local comparisons. Otherwise one should use the finite additive character group, or separately check this divisibility obstruction.

## 6. A more flexible balancing criterion

Here is an alternative to requiring exact scalar inertia for the argument of §5. Let T denote the physical type-constant scalar arrays (one basis vector per type). Suppose one has a type-projection-stable totally isotropic physical subspace U for the dot product, containing T. Assume the array of centres belongs to \(U\otimes M\), and \(P_r^{-1}(T\otimes M)\subset U\otimes M\) in both signs r. Then the additional right hand side \(\ell=(\mathbb C_{{\rm top},\delta_{j(q)}}(w_q,-))_q\) belongs to \(U\otimes M\) by typewise stability and the residual pairing identification. For every type-constant test h,
\[
     \langle P_r^{-1}\ell,h\rangle
      =\langle\ell,P_{r\chi}^{-1}h\rangle=0,
\]
using the transpose identity. Thus \(P_r^{-1}\ell\) is balanced even when the right hand side is not type-constant. In the affine endpoint constructions one can take the span of the type indicators, the individual zero-sum indicator corrections, and the matched and spare indicators as needed. Each repeated indicator has support size divisible by three and the intersections also have size divisible by three. This criterion is for the dual continuation and dimension count. Uses of actual vanishing of \(\mathbb C\) in other computations still require separate checks.

## 7. Simultaneous finite character argument

There is a direct group formulation requiring no choice of a splitting of a finite 3-group. Let \(\mathcal B\) be the finite additive group of pure forms of the chosen precision with \(\mathbb C\) of the specified level. Let \(\mathcal T\) consist of pairs \((\mathbb B,z)\) as in (8), modulo coboundaries in z. It is a finite abelian group, with kernel the ordinary dual Selmer space when projecting to the first factor. The continuation in §5 is additive in this pair, since the fixed-centre term is linear in \(\mathbb C_{\rm top}\). The image in \(\mathcal B\) is the precise annihilator of the homogeneous variation matrix, by §4. The size of this image and of the kernel are unchanged under the indicated balanced switches.

If the shifted functional is zero on every element of \(\mathcal T\), first use its restriction to \(\mathbb B=0\) to obtain an actual lift \(X_{m+1}\) with its local data by ordinary Poitou–Tate. At this lift the shifted and pure evaluations on admissible forms coincide, since the added cochain \(su\) has level m and so contributes a term defined on \(X_{m+1}\). The remaining equations ask that the negative initial functional in \(\mathcal B^*=\operatorname{Hom}(\mathcal B,\mathbf Q_3/\mathbf Z_3)\) belong to the image of the homogeneous variation map. This is equivalent to vanishing on its annihilator by finite-group duality. The converse follows by evaluating at any solution. In particular the higher exponents of \(\mathcal B\) cause no obstruction to this equivalence. They matter separately when using a switching argument expressed only with elementary abelian top outputs.

## 8. The scalar restriction of the affine annihilator

Use the positive convention \(X=x+\lambda\xi\) of fano-jet-affine. Normalize the residual symmetric pairing by \(\beta(x,z)=e(\lambda\tilde x,\tilde z)\) with e the alternating two-layer Weil pairing. In representing a test of (14), choose the leading matrix of \(B^+(x,\lambda^m z)=e(\Pi x,z)\) to be \(\overline\Pi=-P\), and the leading vector representing \(\Omega(\lambda^m z)\) against e to be c. Such a choice of the form is possible by the adjoint identity in (14) and averaging. The cancellation on the extra layer required by the bound on b is exactly
\[
                    -P\eta(g)+\chi^m(g)\rho(g)c-c=0 .
\]
For an element h of the splitting kernel, the leading discrepancy of \(\mathbb C=\partial B^+\) in the last two layers is given by
\[
               [f(h),-P]=P f(h)-f(h)P.
\]
Moreover, identifying the functional with its residual vector by \(\beta\), the test reads
\[
                     y(h)=-P\xi(h)+f(h)c+u_{\rm top}(h).
\]
This uses \(X(h)=\lambda\xi(h)\) and the fact that \(h-1\) on the two-layer vector of \(\Omega\) acts as \(\lambda f(h)\) on the leading coefficient. Thus (14) makes both components of the discrepancy zero on the splitting kernel, as asserted at the end of §3. This calculation concerns the ordinary affine test contribution. A preassigned high pure form of the augmented problem contributes its own discrepancy in addition.

## 9. Coherent evaluation under finite differences

When an alternating sum in switch variables is needed, there is no need to split a differential linearly over \(\mathbf Z/3^n\). Given a fixed finite ramification set for one experiment, use the compact cocycle \((D,(F_v))\) with the compact-support sign convention of §1. Its trace is an additive map on compact 3-cocycles with values in \(\mathbf Q_3/\mathbf Z_3\), vanishing on boundaries. It extends as an additive map to the whole group of compact 3-cochains since the target is divisible. This evaluation agrees with the actual trace on every assignment satisfying the lower equations. Thus for degree bounds one can work on the unrestricted cochain expressions before imposing the lower equations, provided their finite supports and the intended transport choices are uniform. Additivity then preserves vanishing of every prescribed alternating difference. This observation by itself makes no assertion about the explicit value of a highest-degree symbol computed with lower equations unsatisfied.

## 10. The continuation of augmented exceptional tests

There is a direct finite matrix statement at the level of §§1–3,7. It concerns the algebra of endpoints, without presuming that the corresponding highest coefficients have been realized by any particular switch calculation. Use \(s,t=s\chi^{m+1},\rho_s\), affine action \(g*w=\rho_s(g)w+x(g)\), block indices, positive centres and graph matrix C as in fano-jet-affine. Here C denotes the raw edge matrix only. For an admissible augmented pair \((\mathbb B,z)\) use
\[
             \beta(D_h w,v)=\mathbb C_h(w,\lambda^m v)
             \qquad(h\in G_L).
\]
Thus \(D_h^\dagger=(-1)^{m+1}D_h\). Both \(h\mapsto D_h\) and \(h\mapsto z(h)\) are additive on \(G_L\). Take the scalar references \(\delta_i\) with exact scalar action, so \(D_{\delta_i}=0\), and write \(w_i=-\xi(\delta_i),\ v_i=z(\delta_i)\).

Use the first two lines of (1) in fano-jet-affine unchanged, with the preceding \(v_i\), and in line 3 take
\[
        d_{h,j}=-\xi(h)-f(h)w_j,\qquad
        e_{h,j}=z(h)+D_h w_j-f(h)v_j .
\]
These are the actual contractions against the respective affine first answers and the augmented residual answers of §5. Indeed line 3 has \(w_j\) on all matched A sites and variable corrections at B only, so that the right hand side on A is \(z(h)+D_h w_j\) and the B and spare terms are unaltered. If forcing the geometric centres by §9 of that note instead, the corresponding \(d=0\) and
\[
                 e=z(h)+D_h w_j-f(h)v_j+\sum b_q v_{j(q)} .
\]
If the differences of the scalar reference centres span M, the vanishing of
\[
          \beta(d_A,e_B)+(-1)^{m-1}\beta(d_B,e_A)
\]
for the endpoints A,B is equivalent to the existence of P and c with
\[
\begin{gathered}
 P^\dagger=(-1)^mP,\quad P\rho_s(g)=\chi^m(g)\rho_s(g)P,\quad
 P x(g)=\chi^m(g)\rho_s(g)c-c,\\
 D_h=f(h)P-P f(h),\qquad z(h)=-P\xi(h)+f(h)c .                 \tag{A}
\end{gathered}
\]
To see this use spanning as in (14) of the affine note to obtain \(e=Pd\), \(v_i=Pw_i+c\) and the first line. The remaining equation is
\[
        z(h)+P\xi(h)-f(h)c+(D_h-f(h)P+P f(h))w_j=0 .
\]
Subtracting two instances gives the matrix identity, then substituting back gives the vector identity. Exactly the same equation occurs with the modified geometric endpoint, by the defining constraints on \(b_q\). The converse follows by substitution. By §8 above one may then cancel both leading discrepancies on \(G_L\). The precise cochain change matters. Add to the pair the ordinary affine correction \(\widehat{\mathbb B},\widehat\Omega\) with leading \(-P\), leading translation c. Its extra layer cancels by the identity on x. In (5) for this correction choose the top of \(\widehat u\) to be minus the top of \(\widehat{\mathbb B}(X,-)+\partial\widehat\Omega\), evaluated on the current two-layer lift. Thus the ordinary affine test y of this correction is literally zero, and the leading L condition follows by differentiation of y on the current graph. The same condition holds on the whole semidirect product since top L is independent of the scalar section. Equations (2)–(3) show that the correction changes no actual value. The combined data have top \(u=z+\widehat u\), not generally z. On \(G_L\) this equals \(z(h)+P\xi(h)-f(h)c=0\), and the matrix discrepancy there is \(D_h+[P,f(h)]=0\).

This equivalence is stable under any of the balanced blocks. In fact the first answer \(w_q\) satisfies
\[
        F_q w_q=-\xi(\delta_q)+\sum_{p,g}C_{q,pg}\chi(g)(g*w_p)
\]
with \(\delta_q=\delta_{j(q)}\), while a dual answer \(\nu_q\) must satisfy
\[
        F_q\nu_q-\sum_{p,g}C_{q,pg}\rho_t(g)\nu_p
                = z(\delta_q)+D_{\delta_q} w_q .
\]
One has \(\rho_t(g)(Pw_p+c)=\chi(g)(P(g*w_p)+c)\). Since C kills the sign array, the left side on \(\nu_q=Pw_q+c\) is exactly \(-P\xi(\delta_q)+F_qc+[F_q,P]w_q\). This proves the formula for the dual residues by invertibility. In particular it remains valid when the preassigned high form is nonzero. On \(G_L\) the old \(f,\xi,z\) change by \(A_b I,-U_b,PU_b+cA_b\) in the notation of the affine note. Hence (A) continues to hold since \(\mathbb C\) does not change under scalar twists. This also shows that the endpoint criterion detects both parts of the restriction of the augmented discrepancy to \(G_L\), once the initial line frame is present.
