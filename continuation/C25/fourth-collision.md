# C25. A fourth-level collision preserving all third-level costs of the mark

Continue [collision.md](collision.md) and [C12/third.md](../C12/third.md). Use $U=\gamma$, and suppose (215) of that note holds in an integral orthogonal signed basis. In particular $P$ denotes the orthogonal projector on the first of $w,d,r$ and commutes with the Galois action through $\lambda^3$. Write
$$
     x=N_2,\qquad y=C_2=P x,\qquad
               k_d(g)=\big([P,\rho(g)]/\lambda^3\big)_{wd}\bmod\lambda .
$$
Both $x,y$ are second Selmer. Assume $k_d$ is nonzero on $\ker(b,\psi,\gamma)$. We can alter the seed so as to **set**
$$
                  \langle[x],[y]\rangle_{\rm CT}=0                  \tag{143}
$$
while preserving the value of $\Phi_x(LX)$ up to the extension degree whenever $LX$ is first Selmer. The assertion concerns this preparatory step, without Sha or prime-value hypotheses. It will be useful if the $k_d$ and the internal $d,r$ skew reading on the rotation kernel are proportional, so changing the second lift by a bottom correction on old scalar probes may affect both costs at once.

## 1. The local data

Repeat [collision.md](collision.md) §§1–4 using $h$ in the rotation kernel with $k_d(h)\ne0$, and $g$ as there, adjusting $c,\tau$ independently by the untouched probes. Include the fixed action through the necessary precision in the preseed choices. We now have
$$
              \rho([g,h])\equiv1\pmod{\lambda^4},\qquad
       R_{wd}\ne0,\quad R=(\rho([g,h])-1)/\lambda^4\bmod\lambda.     \tag{144}
$$
Indeed $B_\gamma$ acts by $-1$ on $w$ and $+1$ on $\langle d,r\rangle$. It therefore commutes with the second digit of $h$, since this digit is block diagonal. To calculate order four take the additive difference $\rho(g)\rho(h)-\rho(h)\rho(g)$ and then multiply by $\rho(g)^{-1}\rho(h)^{-1}$. Through this order the only off-block term is the commutator of $B_\gamma$ with the third digit of $h$, giving $-2k_d(h)$ at $w,d$. All products between block diagonal terms drop out of that entry. This argument does not require vanishing of the internal second digit. The scalar twist cancels from the group commutator.

Choose the good split prime $p$ as there, using (144) through level five and including $\mu_{27}$, killed by the commutator. Write $R$ also for the corresponding local unramified character at the chosen completion. Choose the line, the attachments and the distinguished $v_*$ as in (136)–(138). The construction gives the same $x$ and actual elliptic lifts in family notation. Set $y=P x$ throughout. At a complete branch $x$ is a second torsion Kummer with vector $a_i e+\lambda m$ in the notation of (141). The value of $y$ there is the second torsion Kummer with vector $P(a_i e+\lambda m)$ since $P$ commutes through length three, including on the branch scalar twist. Thus at good fresh specializations $y$ is locally actual as well. At the selected copies of $p$ both are unramified by §3 of collision.md. Elsewhere the old conditions persist as there.

Equation (142) is valid with right side zero, since the old action is now trivial through level four. Hence $\Phi_x(LX)$ retains its old value times the field degree. We next compute the different, fourth-level effect on (143).

## 2. Comparing local fourth lifts

Use $A_4=T/\lambda^4T=W[9]$ and $A_2=T/\lambda^2T=W[3]$ in the varying twist. Write the inclusion $A_2\to A_4$ as multiplication by $3$, and the quotient as reduction. Use the Weil pairings to $\mu_9,\mu_3$ in the respective levels. In additive notation the first pairing reduces to the second, and pairing a bottom inclusion with a lift gives the bottom inclusion of the reduced pairing. In products of cochains below the appropriate Weil pairing is implicit. The integral Hermitian self-adjoint projector $P$ is also self-adjoint for these pairings.

On the punctured parameter line choose any cochain lift $X_4$ of $x$ to $A_4$, and write $dX_4=3 z$ with $z$ valued in $A_2$. Over every complete branch choose the fourth torsion Kummer $X_{4,i}$ agreeing with the second representative. Then $\delta_i=(X_4-X_{4,i})/3$ satisfies $d\delta_i=z$. Thus $z\cup y$ is exact there. The argument of [C12/secondary.md](../C12/secondary.md) §1 applies with this exactness in place of the boundary vanishing of $y$: after a degree-three parameter pullback there exists $W_0$ with
$$
                               dW_0=z\cup y .
$$
For clarity one can use a further map $u=v-\xi^2 v^3$ as in §4 of collision.md, retaining all split comparisons and (138). Indeed zero residues give extension to the projective line, the constant term is zero by cohomological dimension two over the positive number field, and the degree kills the other summand. As usual one uses continuous cochains of the arithmetic fundamental group on these punctured lines, by the comparison in that reference.

At each final branch the local CT class is therefore the Brauer class
$$
                           \delta_i\cup y-W_0 .                       \tag{145}
$$
Its residue $\theta_i$ is a character over the branch field, with parameter $h_i$ the normalized linear factor $1-v/r_i$ there. At good boundary specializations (145) indeed computes CT, since the local torsion fourth lift specializes to an actual fourth Kummer. The identity of second representatives over the complete field holds over a punctured henselian neighborhood for the finite data. After spreading out and using Hensel, the invariant is that of $\theta_i\cup[h_i]$, with the fixed residue orientation. This is the proof of (201), now using a branch lift of the first entry. Reciprocity over the branch fields as in §6 of collision.md gives for the sum of the fresh changes the negative of the contributions of these symbols at the selected copies of $p$.

## 3. A local primitive

Work henceforth on the line over the chosen completion at $p$. All fields and roots used in the local calculation split there. Through level four the action is purely scalar, and $P$ commutes with it. The coefficients $\mu_9$ are constant and we use compatible identifications by $\mathbf Z/9$ and $\mathbf F_3$.

The class of $x\cup P x$ is zero on the local parameter line. Indeed at each complete branch $x$ and $P x$ factor through the cyclic scalar action of order three as torsion Kummers. Their paired product is a class from that cyclic group with trivial coefficients $\mathbf F_3$, killed on inflation since $\mu_9$ is present. The class is thus unramified on the affine line and zero at the old input, where the second cocycles are unramified. By the Kummer sequence the degree-two cohomology on this punctured affine line injects into the Brauer group, since the Picard group of the localization of a polynomial ring is zero. We may work on the affine line throughout this local computation. Take a one-cochain $T_0$ with $dT_0=x\cup P x$, and lift it arbitrarily to $\widetilde T_0$ modulo nine.

Define the two-cochain
$$
 \begin{split}
       H(x,z)(g,h)&=\langle x(gh),P z(g,h)\rangle_3,\\
       B(X_4)&=\tfrac12\left(
         (X_4\cup P X_4-d\widetilde T_0)/3-H(x,z)\right).
 \end{split}                                                       \tag{146}
$$
The division takes the cochain with values in the kernel of reduction modulo three back to $\mathbf F_3$. Then $dB(X_4)=z\cup y$. Indeed, using alternating self-duality and $dx=dz=0$ gives
$$
              dH(x,z)=-x\cup P z-z\cup P x.
$$
The derivative of the divided expression is $z\cup P x-x\cup P z$. Moreover for any other lift $X_4^0$ with $\delta=(X_4-X_4^0)/3$ we have
$$
                B(X_4)-B(X_4^0)
                       =\delta\cup y-\tfrac12 dJ,\qquad
           J(g)=\langle x(g),P\delta(g)\rangle_3 .                   \tag{147}
$$
Indeed $dJ=\delta\cup P x-x\cup P\delta+H(x,d\delta)$, and the cross terms in the divided expression of (146) are $\delta\cup P x+x\cup P\delta$. These are identities of cochains, with the usual left action.

For any local cocycle lift $X_4^0$, the class $B(X_4^0)$ is closed. If this lift is unramified, or is a cocycle factoring through the scalar cyclic group, its class is zero. In fact multiplication by three takes it, up to the factor $1/2$, to the class of $X_4^0\cup P X_4^0$ in $H^2(\mu_9)$. The coefficient inclusion $H^2(\mu_3)\to H^2(\mu_9)$ is injective over a field by Kummer theory. The paired product vanishes in the unramified case by cohomological dimension, and in the cyclic case since the scalar character lifts to $\mathbf Z/27$ using $\mu_{27}$. Explicitly the generator of $H^2(\mathbf Z/3,\mathbf Z/9)$ is the extension $0\to\mathbf Z/9\to\mathbf Z/27\to\mathbf Z/3\to0$.

## 4. Reading the change

By (146) the class $\mathcal D=B(X_4)-W_0$ is closed on the local punctured affine line. At zero and at $v_*$ it computes the CT contribution, by (147) using unramified actual fourth lifts. Such lifts exist since both points have good reduction and the second class is unramified, including matching its unramified representative.

At a complete branch take $X_4^0$ to be the torsion cocycle computed with the **pure scalar** action through level five, dropping the term $\lambda^4 R$ of the old action. It is a cocycle through level four, agrees with $x$ at second level and factors through the cyclic scalar group. The actual fourth torsion cocycle used in (145) differs from it by
$$
                    X_{4,i}-X_4^0=\lambda^3 a_i R e
                              \pmod{\lambda^4}.
$$
This follows by dividing by $\lambda$ in the torsion formula. Thus (147) compares $\mathcal D$ with (145) by the additional class
$$
          (-\lambda a_i R e)\cup y
                        =c_0 a_i^2\,\beta(R e,P e)\cup\tau          \tag{148}
$$
for a fixed nonzero unit $c_0$, since $3=-\lambda^2$, the upper of $y$ is $a_i\tau P e$ and the last digit pairs with the first via the residual form. The evaluation $\beta(R e,P e)$ is nonzero unramified. In fact $R$ is skew up to a scalar by the similitude relation, and its scalar part is zero since the commutator acts trivially on the cyclotomic character through the required precision. Hence the diagonal terms vanish, and $e=-w-d$ gives the nonzero $w,d$ entry of (144) up to a unit.

Subtract from $\mathcal D$ the sum of the symbols $\theta_i\cup[h_i]$ and of (148) with $\tau$ replaced by its constant orientation multiple of $[h_i]$. The difference has no residues on the affine line, so its two values at $v_*$ and zero are identical. Thus the change of the actual local CT contribution, minus the sum of the residue symbols there, is a fixed nonzero unit times
$$
                  2\operatorname{inv}_p(\beta(R e,P e)\cup[\pi_p])
                     \ne0,
$$
by (138). This is exactly the net change after adding the fresh terms of §2. The conjugate completion gives the same value by the equal signs on $w,d$ and the positive fourth power of $\lambda$ in (144). Choosing zero, one or two of the split copies as in §6 of collision.md therefore gives any desired total, proving (143) with the stated simultaneous preservation.
