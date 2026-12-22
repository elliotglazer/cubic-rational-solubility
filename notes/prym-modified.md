# The full Prym images, their strict duals and fixed-factor slack

Working calculations, 21 December 2026. Use the notation and hypotheses of [image.md](image.md) §§1–2 and [prym-quotient.md](prym-quotient.md) §§1–3, writing \(C,D',a,b,g,f\) as in the former. These are finite isogeny-Selmer identities, with finiteness of the relevant 3-primary Tate–Shafarevich groups assumed when using their perfect pairings. They do not yet show that the required numerical bounds can be attained by twists. Indices are modulo two. All logarithms are base three.

## 1. Images and orthogonal complements

Put
\[
 Z_{P_i}=\operatorname{im}(\Sha K_i\to\Sha P_i),
 \quad Y_{C_i}=\operatorname{im}(\Sha Q_i\to\Sha C_i),
\]
and define \(Z_{Q_i},Y_{R_i}\) using \(D'_i,Q_i,P_i,R_i\) in place of \(K_i,P_i,Q_i,C_i\). Here and throughout take 3-parts. The two displayed groups pair perfectly by adjunction, as do the other two. The alternating polarization pairing on \(\Sha P_i\) restricts to \(Z_{P_i}\) via the composite \(Z_{P_i}\to Y_{C_i}\) induced by \(j_i\) followed by projection. At the odd prime three the pairing for a polarization is alternating. In particular the point criterion of image.md §2 holds with \(B_{C_i}\) replaced throughout by \(Y_{C_i}\) and \(B_{R_i}\) by \(Z_{P_i}\). This replacement disposes of the kernel of \(a\) on the marked lift. Indeed cyclicity of \(Z_P\) forces the image of its marked class to vanish in \(Y_C\), after which independence of the projected marked Kummer from torsion forces positive rank and hence vanishing of both \(Y_C\) and \(Z_P\) in the stated dimension bound.

Use \(S_u\) for the ordinary isogeny Selmer group and \(s_u\) for the log-order. Identify \(S_{a_i},S_{b_i}\) as subgroups of \(H^1(k,A_i[N])\). By the two commutative squares
\[
 S_{a_i}\subseteq S_{b_i},\qquad \lambda_i S_{b_i}\subseteq S_{a_{i+1}} .
\]
With \(\delta_N\) the multiplication-by-\(N\) Kummer, put
\[
 \mathscr R_i=S_{a_i}\cap\delta_N A_i(k),\quad
 \mathscr S_i=S_{b_i}\cap\delta_N A_i(k),\qquad
 R_i^*=\log|\mathscr R_i|,\quad S_i^*=\log|\mathscr S_i|,\quad e_i=S_i^*-R_i^*.
\]
These use the point subgroup, not the full ordinary \(N\)-Selmer group. If \(N\Sha A_i=0\), one recovers that subgroup by taking the image of \(S_{N^2:A_i\to A_i}\) under multiplication by \(N\). The local descriptions in prym-quotient.md §3 identify \(\mathscr R_i,\mathscr S_i\) with the global Kummers represented everywhere in \(rP_i(k_v), I_i^\vee Q_i(k_v)\), respectively.

The image of \(\mathscr R_i\) in \(\Sha K_i\) is exactly \(\ker(\Sha K_i\to\Sha P_i)\). In fact the cohomology kernel is the connecting image of \(A_i(k)\) by \(r\). The connecting image of \(M\) is represented by the coboundary of \(I\widetilde M\) with \(N\widetilde M=M\). It is locally trivial exactly for \(\delta_N M\in S_{a_i}\). Likewise the kernel for \(D'_i\to Q_i\) is the image of \(\mathscr S_i\). Thus \(Y_{C_i}\) is the annihilator of the first kernel and \(Y_{R_i}\) of the second.

For any arrow \(u\) out of \(C_i\) or \(R_i\) define \(J_u^+\) as the preimage of \(Y_{C_i}\) or \(Y_{R_i}\) in \(S_u\). This subgroup contains all global Kummers. It is obtained by testing the usual composition obstruction, for \(u b_i\) or \(u a_i\), against **only** \(\mathscr R_i\) or \(\mathscr S_i\), respectively. This follows from the preceding annihilator description and compatibility of the composition pairing with Cassels–Tate. The radical statements below also follow directly by annihilators for finite perfect pairings. For instance a class of \(S_{a_i}\) annihilates \(S_{f_i}\) exactly if its image in \(\Sha K_i\) lies in \(\operatorname{im}(f_i^\vee:\Sha D'_{i+1}\to\Sha K_i)\). Lifting and adjusting its Kummer representative proves that this annihilator inside \(S_{a_i}\) is the image of \(S_{f_{i+1} b_{i+1}}\) under \(f_{i+1}^0\).

## 2. The two exact modified Euler differences

For \(j=i+1\) define \(J_{f_j}^-\) to be the image in \(S_{f_j}\) of
\[
  \{X\in S_{f_j b_j}: f_j^0 X\in\mathscr R_i\}.
\]
Define \(J_{g_i}^-\) to be the image in \(S_{g_i}\) of
\[
 \{X\in S_{g_i a_i}:g_i^0 X\in\mathscr S_i\}.
\]
Thus \(J_u^-\subseteq J_u\subseteq J_u^+\), with \(J_u\) the glue-image condition of image.md. Write \(t_u^\pm=\log|J_u^\pm|\). Put
\[
 \mathscr B_j^0=\{z\in S_{b_j}:\lambda_j z\in\mathscr R_i\},\qquad
 u_j=\log|\mathscr B_j^0/\mathscr R_j|.
\]
Here \(u_j\) is the dimension of the kernel of \(\lambda_j\) on \(S_b/\mathscr R\) in grade \(j\). In particular \(u_j\ge e_j\). Write \(h_i=\dim V_i(k)\), and \(G_i=\sum_v\log|G_i^Q/G_i^P|\), the local excess of prym-quotient.md §1. Assume as there that \(A_i[N],T_i,U_i,F_i\) have zero global invariants. Then
\[
 \boxed{\displaystyle
 t_{f_i}^+-t_{f_j}^-=\kappa_{f_i}-h_j-R_i^*+R_j^*+u_j,\qquad
 t_{g_i}^+-t_{g_i}^-=G_i-e_i.}
\]
To see the first formula put \(H=\mathscr R_i\cap f_j^0 S_{f_j b_j}\). By the radical computation in §1,
\(t_{f_i}^+=s_{f_i}-R_i^*+\log|H|\).
The inverse image of \(H\) in the displayed strict composite has log-order \(s_{f_i^\vee}+\log|H|\), since the rational kernel of \(a_i\) vanishes. Its projection to \(J_{f_j}^-\) loses \(\log|\mathscr B_j^0|-h_j\) by the ordinary composition sequence. Indeed the kernel is the image of \(\mathscr B_j^0\) under inclusion of the glue kernel. The rational connecting term \(V_j(k)\) has dimension \(h_j\), embeds in \(S_{b_j}\) because \(D'_j[f_j b_j](k)=0\), and belongs to \(\mathscr B_j^0\) by commutativity. This proves the formula. For \(g_i\), replace \(H\) by \(\mathscr S_i\cap g_i^0 S_{g_i a_i}\). The projection loses \(\log|\mathscr S_i\cap S_{a_i}|=R_i^*\), because \(g_i^0\) acts as the identity on glue kernels and \(T_i(k)=0\). Now \(\kappa_{g_i}=G_i\).

Adding over grades using \(\sum_i\kappa_{f_i}=\sum_i(h_i-G_i)\) yields
\[
 \sum_i(t_{f_i}^+-t_{f_i}^-)=\sum_i(u_i-G_i),\qquad
 \sum_i(t_{f_i}^+-t_{f_i}^-+t_{g_i}^+-t_{g_i}^-)=\sum_i(u_i-e_i).
\]
In particular \(e_i\le G_i\) and \(\sum G_i\le\sum u_i\). If \(u_i=e_i\) in both grades then all strict and upper conditions coincide. Without that equality, the first boxed identity alone is not a difference between two upper groups. It gives an interval for that difference, of width \(\sum(u_i-G_i)\).
## 3. Computing the slack at residual level

Use \(L_i\) and \(L_i^*\) for the local structures called \(\mathcal L_i,\mathcal L_i^*\) in prym-quotient.md §2. For \(\alpha\) in the \(L_i\)-Selmer group define
\[
 \xi_i(\alpha)\in\bigoplus_v A_i(k_v)/I_i^\vee Q_i(k_v)
\]
by taking \(I_i^\vee u_v\) for \(d u_v=j_i I_i\alpha_v\), where this \(d\) is a Galois coboundary. Its kernel is the \(L_i^*\)-Selmer group. Identify \(\mathscr R_i,\mathscr S_i\) with their representatives in \(A_i(k)/N\), put \(W_i^A=(A_i(k)/N)/\mathscr R_i\), and let
\[
 \ell_i:W_i^A\longrightarrow \bigoplus_v A_i(k_v)/I_i^\vee Q_i(k_v)
\]
be localization. Its kernel has dimension \(e_i\) and lies in \(W_i^A[\lambda_i]\). Put \(\pi_i=\dim A_{i+1}(k)/\lambda_i A_i(k)\). Then
\[
 \boxed{\displaystyle u_i-e_i=s_{L_i^*}-\pi_i+
 \dim\bigl(\ell_i(W_i^A[\lambda_i])\cap \xi_i(S_{L_i})\bigr).}
\]
Indeed each \(z\in\mathscr B_i^0\) maps to a class in \(H^1(k,A_i)\) killed by \(\lambda_i\). Choose a lift \(\alpha\in H^1(k,F_i)\). Because \(z\in S_{b_i}\) its local images lie in \(G_i^Q\), equivalently \(\alpha\in S_{L_i}\). Thus \(z=\iota\alpha+\delta_N M\), with \(\iota\) induced by \(F_i\subset A_i[N]\). The condition \(\lambda_i z\in\mathscr R_{i+1}\) means \(M\) modulo \(\mathscr R_i\) belongs to \(W_i^A[\lambda_i]\). To test whether the sum is in \(S_{b_i}\), consider \(u_v+j_i I_i\widetilde M\) with \(N\widetilde M=M\). Its \(I_i^\vee\)-image is \(I_i^\vee u_v+M\). Its coboundary lands in \(D'_i\), and that coboundary is trivial there exactly when the image is in \(I_i^\vee Q_i(k_v)\). This is precisely \(\xi_i(\alpha)+\ell_i(M)=0\). All such pairs give classes by the same argument. The kernel on pairs modulo \(\mathscr R_i\) consists of
\[
  \bigl(\partial_{\lambda_i}Y,-(N/\lambda_i)Y\bigr),
  \qquad Y\in A_{i+1}(k)/\lambda_i A_i(k).
\]
Here \(N/\lambda_i=-(N/3)\lambda_{i+1}\), and the first component embeds the quotient by the Kummer sequence. Counting gives the identity.

In particular \(\sum_i u_i\le\sum_i s_{L_i^*}\): the sum of the two \(\lambda\)-kernel dimensions on \(W^A\) equals the sum of its two cokernel dimensions, at most \(\sum_i\pi_i\) since \(W^A\) is a quotient of \(A(k)/N\) across the two grades. Conversely \(\sum_i(u_i-e_i)\ge\sum_i s_{L_i^*}-\sum_i\pi_i\). In the absence of rational 3-torsion, \(\sum_i\pi_i=\operatorname{rk} A(k)\).

## 4. Which global Kummers occur in the strict spaces?

One should not add an assumed torsion floor to the lower spaces in §2. For \(y\in R_{i+1}(k)\) and \(z\in C_i(k)\), the exact tests are
\[
 \partial_{f_i} y\in J_{f_i}^-
  \Longleftrightarrow \partial_{a_{i+1}} y\in\mathscr R_{i+1}+\lambda_i S_{b_i},
 \qquad
 \partial_{g_i} z\in J_{g_i}^-
  \Longleftrightarrow \partial_{b_i} z\in\mathscr S_i+S_{a_i}.
\]
For the first, lift by the composite Kummer of \(y\), whose projection under \(f_i^0\) is \(\partial_{a_{i+1}}y\). Changing the lift changes that projection by exactly \(\lambda_i S_{b_i}\). The second uses the other commutative square in the same way. Thus the difference \(t^+-t^-\) can already account for global point classes with no strict lift.

More precisely there are natural injections
\[
 \frac{R_{i+1}(k)/f_i C_i(k)}
      {\{\text{strict Kummers}\}}
 \hookrightarrow\frac{S_{a_{i+1}}}{\mathscr R_{i+1}+\lambda_i S_{b_i}},
 \qquad
 \frac{C_i(k)/g_i R_i(k)}
      {\{\text{strict Kummers}\}}
 \hookrightarrow\frac{S_{b_i}}{\mathscr S_i+S_{a_i}},
\]
defined by the connecting maps just used. The dimensions of the targets are exactly
\[
  \log|S_{a_{i+1}}|-\log|S_{b_i}|-R_{i+1}^*+R_i^*+u_i,\qquad G_i-e_i.
\]
The second uses \(\kappa_{b_i}=G_i\). The dimensions of these four targets sum to \(\sum_i(u_i-e_i)\). In fact the second target already equals \(J_{g_i}^+/J_{g_i}^-\) in dimension. The first is distributed between the two \(f\)-grades according to the rank of the composition obstruction.

