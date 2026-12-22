# Intrinsic quotient Selmers and the fixed-factor local excess

Working calculations, 21 December 2026. This note treats the linear algebra for the proposed Prym quotient, not the existence of a slice or the arithmetic switches needed to realize the numerical targets.

## 1. Quotients, grades and Euler characteristics

Work 3-primarily, up to isogenies of degree prime to three. Index grades by \(i\bmod2\). Let
\[
 P_i\xrightarrow{j_i}Q_i=P_i^\vee\xrightarrow{d_i}P_{i+1},
 \qquad d_i j_i=\lambda_i,\quad
 \lambda_{i+1}\lambda_i=-3 .
\]
Signs of dual maps are harmless. Let \(A_i\) be principally polarized, \(I_i:A_i\to P_i\) an inclusion commuting with \(\lambda\), with \(j_i I_i\) injective on 3-primary torsion as well. Put \(r_i=I_i^\vee j_i\), and suppose \(r_i I_i=N\) for an integer \(3\mid N\). For clarity assume both inclusions have trivial kernels; replacing the integral factors by their saturations away from three gives the same 3-primary formulas. Put
\[
 R_i=P_i/I_i A_i,\quad B_i=Q_i/j_i I_i A_i,\quad
 K_i=\ker r_i=B_i^\vee,\quad D_i=\ker I_i^\vee=R_i^\vee .
\]
The maps induced on the quotients are \(j_{0i}:R_i\to B_i,\ d_{0i}:B_i\to R_{i+1}\). Their duals are the corresponding restrictions \(K_i\to D_i,\ D_{i+1}\to K_i\). Write \(F_i=A_i[\lambda]\), \(T_i=\ker j_i,\ U_i=\ker d_i,\ W_i=P_i[\lambda]\). Use the nondegenerate form on the branch module to write
\[
 \ker d_{0i}=V_i=U_i/F_i,\qquad
 \ker d_{0i}^\vee=V_{i+1}^*=F_{i+1}^\perp\subset U_{i+1}.
\]
Here \(F_i\) inside \(U_i\) is via \(j_i I_i\), and \(*\) denotes the indicated branch dual, with the cyclotomic grade indicated separately. We have \(\ker j_{0i}=T_i\). These assertions follow from the kernel diagram since the maps on the \(A_i\) are respectively the identity and \(\lambda_i\). Assume \(F_i\) isotropic and \(F_i(k)=T_i(k)=U_i(k)=0\).

At a completion \(k_v\) put
\[
 G_i^P=\ker(H^1(A_i)\to H^1(P_i)),\qquad
 G_i^Q=\ker(H^1(A_i)\to H^1(Q_i))
\]
on 3-primary parts. They are killed by \(N\), and \(G_i^P\subset G_i^Q,\ \lambda G_i^Q\subset G_{i+1}^P\). Use \(p_i=\log_3|G_i^P|,\ q_i=\log_3|G_i^Q|\) locally and \(g_i=\sum_v(q_i-p_i)\). Let
\[
 h_i=\dim V_i(k),\qquad a_i=\dim(W_i/F_i)(k).
\]
For an isogeny write \(\kappa_f=s_f-s_{f^\vee}\) for its Selmer dimension minus that of its dual. Then
\[
 \kappa_{j_{0i}}=g_i,\qquad
 \kappa_{d_{0i}}=\kappa_{d_i}-\kappa_{\lambda_i|A_i}
       +h_i+\sum_v(p_{i+1}-q_i).
\]
Indeed the local logarithmic cokernel-minus-kernel expression is additive in an exact ladder. For example use
\(0\to A_i(k_v)\to Q_i(k_v)\to B_i(k_v)\to G_i^Q\to0\)
above its analogue with \(P_{i+1}\). The contribution on the last pair is \(p_{i+1}-q_i\). The right exact sequence uses the full kernel if necessary before taking 3-parts. The global invariant correction for \(d_{0i}\) is \(h_i\), since its dual kernel is a submodule of \(U_{i+1}\). The corresponding \(j\)-maps have the same kernel and dual kernel as before. Consequently
\[
 \sum_i\kappa_{d_{0i}}=h_0+h_1-g_0-g_1 .
\]

With at least one twist ramified at a place of original good reduction away from 3, inertia forces all rational 3-primary torsion on these quotients into their \(\lambda\)-kernels. Now \((Q_i[\lambda]/F_i)(k)=V_i(k)\) by the inclusion into the exact sequence with quotient \(T_{i+1}\), and \(R_i[\lambda](k)\) has dimension \(a_i\). Thus the torsion Kummer contributions to \(s_{j_{0i}},s_{d_{0i}}\) have dimensions \(h_i-a_i,\ a_{i+1}\). If one insists on the separate targets
\[
 s_{j_{0i}}=h_i-a_i,\qquad s_{d_{0i}}=a_{i+1}+\delta_i,
 \qquad \delta_0+\delta_1=1,
\]
one needs \(s_{j_{0i}^\vee}=h_i-a_i-g_i\) and
\[
 \sum_i(s_{j_{0i}^\vee}+s_{d_{0i}^\vee})=1 .
\]
These are restrictive. The combined \(\lambda\)-Selmer group of \(B_i\) from \(0\to V_i\to Q_i[\lambda]/F_i\to T_{i+1}\to0\) may admit additional cancellation between the \(j_0\) and \(d_0^\vee\) pieces.

## 2. Exact local lower condition

Denote by \(\mathcal A_i\) the ordinary \(\lambda_i\)-Kummer image on \(F_i\). The preimage \(\mathcal L_i\) of the \(d_i\)-Kummer image on \(F_i\) and the preimage \(\mathcal L_i^*\) of the \(d_{0,i+1}^\vee\)-Kummer image inside \(V_i^*\) are
\[
 \mathcal L_i=\ker(H^1(F_i)\to H^1(Q_i)),\qquad
 \mathcal L_i^*=\ker(H^1(F_i)\to H^1(D_i)).
\]
In particular \(\mathcal L_i/\mathcal A_i\simeq G_i^Q[\lambda]\); the proof is the ordinary Kummer exact sequence on \(A_i\), followed by \(j_i I_i\). It is not generally justified to assume \(\mathcal L_i^*\supseteq\mathcal A_i\).

Put \(Q_i^+=Q_i/(j_i I_i F_i)\), \(P_i^+=(Q_i^+)^\vee\). The map \(I_i^\vee:Q_i\to A_i\) factors through \(Q_i^+\), hence dually \(I_i\) lifts to \(P_i^+\). Define
\[
 H_i=\ker(H^1(A_i)\to H^1(P_i^+)).
\]
Then
\[
 \lambda G_{i+1}^Q\subseteq H_i\subseteq G_i^P .
\]
For the first inclusion, \(d_i\) also factors through \(Q_i^+\). Its factor restricted along \(A_i\) in the quotient identifies with \(I_{i+1}\) after identifying \(A_i/F_i\) with \(A_{i+1}\) by \(\lambda_i\). Dually the map \(Q_{i+1}\to P_i^+\) composed with \(j_{i+1}I_{i+1}\) is the lifted \(I_i\) composed with \(\lambda_{i+1}\) up to sign. Indeed both maps agree after composition to \(P_i\), and a morphism of abelian varieties into a finite kernel is zero.

Take \(\alpha\in\mathcal L_i\) and \(u\in Q_i(\bar k_v)\) with \(du=j_iI_i\alpha\), writing \(d\) here for a Galois coboundary. Then \(I_i^\vee u\) is rational since \(N\) kills \(F_i\). Its class in \(A_i(k_v)/I_i^\vee Q_i(k_v)\) is the obstruction to \(\alpha\in\mathcal L_i^*\). The possible \(u\)'s modulo \(j_iI_iF_i\) are exactly the local points of \(Q_i^+\). Local Tate duality therefore gives
\[
 \mathcal L_i/\mathcal L_i^*
  \simeq \frac{\operatorname{im}(Q_i^+(k_v)\to A_i(k_v))}
               {\operatorname{im}(Q_i(k_v)\to A_i(k_v))}
  \simeq (G_i^P/H_i)^*_{\rm Pontryagin}.
\]
Writing \(b_i=\log_3|H_i/\lambda G_{i+1}^Q|\ge0\) locally, it follows that
\[
 \dim\mathcal L_i^*=\dim\mathcal A_i+\dim G_i^Q[\lambda]-p_i+\log_3|H_i|,\qquad
 \sum_i(\dim\mathcal L_i^*-\dim\mathcal A_i)=\sum_i(q_i-p_i+b_i).
\]
For an ordinary Kummer \(\alpha=\partial_{\lambda_i}M\), take \(u=j_iI_i\widetilde M\) for \(\lambda_i\widetilde M=M\). The obstruction is \((N/\lambda_i)M\bmod I_i^\vee Q_i(k_v)\), with \(N/\lambda_i=-(N/3)\lambda_{i+1}\). Thus \(\mathcal L_i^*\cap\mathcal A_i\) has codimension
\(\dim((N/\lambda_i)^\vee G_i^P)\) in \(\mathcal A_i\). Here \((N/\lambda_i)^\vee\) is a unit times \((N/3)\lambda_i\) and this image is killed by \(\lambda\).

The marked \(\theta\) belongs to \(\mathcal L_i^*\) at every place if locally represented by \(M=r_{i+1}\ell_v\), since \((N/\lambda_i)M\in r_iP_i(k_v)\). For a skew map \(D\) switching grades and commuting with \(\lambda\), \(D\theta\) belongs to the opposite \(\mathcal L_{i+1}^*\) exactly when \((N/\lambda_{i+1})D M\in I_{i+1}^\vee Q_{i+1}(k_v)\) everywhere. This is automatic if \((N/3)\lambda_{i+1}G_{i+1}^P=0\) everywhere. One cannot silently assume that \(D/\lambda\) is an integral endomorphism in the two-neighbor marking.

Every class killed in \(H^1(U_i)\) by a quadratic coboundary belongs to \(\mathcal L_i^*\), since \(H^1(V_i^*)\to H^1(U_i)\) is injective globally by \(F_i(k)=0\). In fact the kernel of \(H^1(F_i)\to H^1(V_i^*)\) has dimension \(h_i\) by the exact sequence for \(U_i/F_i\). The actual dimension of the pure lower image in the dual \(d_0\) group is therefore precisely
\[
                  s_{\mathcal L_i^*}-h_i .
\]

## 3. Glue, and the analogous pure condition in the intrinsic dual

The restrictions
\[
 \mathfrak a_i:K_i\to R_i,\qquad \mathfrak b_i:D_i\to B_i
\]
are dual isogenies with kernels identified with \(A_i[N]\) via \(I_i,j_i I_i\). Write \(\mathcal K_i^-,\mathcal K_i^+\subset H^1(A_i[N])\) for their local Kummer subgroups, respectively. They are dual annihilators via the Weil pairing of \(A_i[N]\). Indeed the kernel pairing of the two restricted isogenies is the inverse of the ordinary one for \(A_i[N]\), by the graphs giving \(A_i\times K_i\to P_i\) and \(A_i\times D_i\to Q_i\); equivalently compute by moving a division through \(r_iI_i=N\). The commutative square with \(j_i\) gives \(\mathcal K_i^-\subseteq\mathcal K_i^+\). Moreover
\[
 \begin{split}
 \mathcal L_i^\dagger&:=\ker(H^1(F_i)\to H^1(K_i))
                      =\iota^{-1}\mathcal K_i^-,\\
 \mathcal L_i^*&=\iota^{-1}\mathcal K_i^+,
 \qquad \iota:H^1(F_i)\to H^1(A_i[N]).
 \end{split}
\]
For example \((\mathcal L_i^*)^\perp\) is the image of \(\mathcal K_i^-\) under the adjoint of \(\iota\), which is the map to \(F_{i+1}\) by \(N/\lambda_{i+1}\) up to sign. Thus \((\mathcal L_i^*)^\perp\subseteq\mathcal L_{i+1}^\dagger\), by functoriality on \(K_i\).

For the intrinsic dual of the \(\lambda\)-isogeny on \(B_{i+1}\), the correct pure lower condition is \(\mathcal L_i^\dagger\), since its source is \(K_i\). The formula of §2 with \(P,Q\) exchanged is
\[
 \dim\mathcal L_i^\dagger=
 \dim\mathcal A_i+\dim G_i^P[\lambda]-q_i+\log_3|H_i^\dagger|,
 \quad H_i^\dagger=\ker(H^1(A_i)\to H^1((P_i/I_i F_i)^\vee)).
\]
For an ordinary Kummer the criterion is now \((N/\lambda_i)M\in r_iP_i(k_v)\). The image of \(\operatorname{Sel}_{\mathcal L_i^\dagger}\) in the dual \(\lambda\)-Selmer group has dimension \(s_{\mathcal L_i^\dagger}-a_i\), since the quotient of \(K_i[\lambda]\) by \(F_i\) is the kernel of the residual map \(W_i/F_i\to F_i\) and \(F_i(k)=0\). The marked \(\theta\) belongs, and the analogous test for \(D\theta\) uses \(G_{i+1}^Q\) in place of \(G_{i+1}^P\).

One can check the sizes of the two glue conditions directly. Let \(\mathcal N_i\subset H^1(A_i[N])\) be the ordinary Kummer of multiplication by \(N\). The images of \(\mathcal K_i^-,\mathcal K_i^+\) in \(H^1(A_i)\) are \(G_i^P,G_i^Q\). Their intersections with \(\mathcal N_i\) are the Kummers of \(r_iP_i(k_v)\) and \(I_i^\vee Q_i(k_v)\), respectively. For the first assertion, in the sequence \(0\to A_i\to P_i\to R_i\to0\) lift a rational point in \(R_i\) by a geometric point of \(K_i\). For the intersection, if its \(A_i[N]\)-valued coboundary equals \(d x\) for a division \(Nx=M\), subtract \(I_i x\) to get a rational point of \(P_i\) with \(r_i\)-image \(-M\). The other calculation is the same. Hence
\[
 \dim_{\log}\mathcal K_i^\pm=\dim_{\log}\mathcal N_i\ \pm(q_i-p_i).
\]
Here \(\dim_{\log}\) denotes base-three logarithm of size, not vector-space dimension. In particular \(\kappa_{\mathfrak b_i}=g_i\).

## 4. Selmers restricted to images of glue isogenies

For this section abbreviate \(g_i^{\rm map}=j_{0i}\) as \(g\) and \(d_{0i}\) as \(d\), with grade indices reinserted on these **maps**. Thus \(g_i:R_i\to B_i\), \(d_i:B_i\to R_{i+1}\) here. Use \(\widehat g_i=g_i^\vee:K_i\to D_i\) and \(\widehat d_i=d_i^\vee:D_{i+1}\to K_i\). Then
\[
 g_i\mathfrak a_i=\mathfrak b_i\widehat g_i,\qquad
 \mathfrak a_i\widehat d_i=\pm d_{i+1}\mathfrak b_{i+1}.
\]

Assume finiteness of all relevant 3-primary Tate–Shafarevich groups. Let \(V_{R_i},V_{B_i}\) denote the images of \(\mathfrak a_i,\mathfrak b_i\) on those groups; these symbols do not denote branch modules. The pairing
\[
  (\mathfrak a_i X,\mathfrak b_i Y)\longmapsto
        \langle X,\mathfrak b_iY\rangle_{K_i,B_i}
       =\langle\mathfrak a_i X,Y\rangle_{R_i,D_i}
\]
is well defined and perfect on these images by functoriality and perfection. Under this pairing \(g_i\) is its own adjoint on the images, while \(d_i\) and \(d_{i+1}\) are adjoints up to sign.

For any isogeny \(f\) on the quotients let \(J_f\subseteq\operatorname{Sel}_f\) be the preimage of the corresponding image subgroup in the source Tate–Shafarevich group. Equivalently \(J_f\) is the image of \(\operatorname{Sel}_{f\mathfrak a}\) or \(\operatorname{Sel}_{f\mathfrak b}\) under the natural quotient map. This follows by adjusting any chosen lift in the Tate–Shafarevich group by a global Kummer class. In particular \(J_f\) contains all the global Kummers, and it is the radical on the \(f\)-side of the appropriate finite-module Cassels–Tate pairing for the composition. Write \(t_f=\dim J_f\) for these elementary groups; for other composite Selmers use \(s\) for logarithmic size.

For \(x\in J_{g_i},y\in J_{d_i}\), choose \(X\in\operatorname{Sel}_{g_i\mathfrak a_i}\) lifting \(x\). Pair \(X\) against \(y\) using the finite-module pairing of
\[
 0\to D_{i+1}[\widehat d_i]\to
 D_{i+1}[\lambda_{B_{i+1}}\mathfrak b_{i+1}]
 \xrightarrow{\widehat d_i} K_i[g_i\mathfrak a_i]\to0.
\]
Here \(\lambda_B=g_{i+1}d_i\). The difference between lifts \(X\) lies in the image of \(\operatorname{Sel}_{\mathfrak a_i}\), which pairs to zero against \(J_{d_i}\). Hence this pairing is intrinsic. It agrees with the displayed image pairing on the images of \(x,y\), by compatibility of the isogeny Selmer pairing and the ordinary Cassels–Tate pairing. See [Morgan–Smith §§3,6](https://arxiv.org/pdf/2103.08530) for the finite-module formula, its radical theorem and its relation to the abelian-variety pairing. On images its left and right radicals are respectively
\[
 V_{R_i}[g_i]\cap d_{i+1}V_{B_{i+1}},\qquad
 V_{B_i}[d_i]\cap g_i V_{R_i}.
\]
Denote its rank by \(\rho_i\).

Here are finite-group dimension checks. First
\[
 s_{g_i\mathfrak a_i}=s_{\mathfrak a_i}+t_{g_i},\qquad
 s_{d_i\mathfrak b_i}=s_{\mathfrak b_i}-h_i+t_{d_i},
\]
by the rational kernel terms. All 3-power rational torsion on \(K_i,D_i\) is zero by the initial invariant assumptions. The second composite is dual to \(d_{i+1}\mathfrak b_{i+1}\). Its Euler characteristic is \(\kappa_{d_i}+\kappa_{\mathfrak b_i}-h_i\) because the local terms are additive and the global invariants subtract \(h_i\). Thus
\[
 t_{d_i}-t_{d_{i+1}}=\kappa_{d_i}-h_{i+1}
                         -s_{\mathfrak a_i}+s_{\mathfrak b_{i+1}} .
\]
The rank of the full pairing \(\operatorname{Sel}_{g_i\mathfrak a_i}\times\operatorname{Sel}_{d_i}\) is \(s_{d_i}-t_{d_i}+\rho_i\): the restriction against \(\operatorname{Sel}_{\mathfrak a_i}\) has right radical \(J_{d_i}\), leaving precisely the intrinsic rank. Its left radical is the image of the composite in the exact sequence above, while its right radical is the image of \(\operatorname{Sel}_{\lambda_{R_i}\mathfrak a_i}\) under \(g_i\mathfrak a_i\). Exactness, including the dimensions \(a_i=\dim R_i[\lambda](k)\) and \(h_i=\dim B_i[\lambda](k)\) of rational torsion, gives
\[
 \boxed{\quad t_{\lambda_{B_i}}=t_{d_i}+t_{g_{i+1}}-\rho_{i+1},
 \qquad t_{\lambda_{R_i}}=t_{g_i}+t_{d_i}-\rho_i+a_i-h_i .\quad}
\]
Equivalently for the first identity, the image in \(J_{g_{i+1}}\) of \(J_{\lambda_{B_i}}\) is exactly the left radical of the intrinsic pairing by the perfect pairing on the image groups. The preimage of a global Kummer is filled by global Kummers by functoriality and the natural quotient on the targets. Its kernel contributes \(t_{d_i}\). The second identity has the rational torsion adjustment \(-h_i+a_i\), as can also be checked by using the full right radical above.

The image argument controls \(V_R,V_B\), not the separate kernels on \(\Sha(K),\Sha(D)\). A remaining issue is whether a marked lift that dies in \(V_R\) or \(V_B\) still has nontrivial image in the original Prym.

