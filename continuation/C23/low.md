# Unramified first and second letters over the original field

This is a local supplement to [positive.md](positive.md) §8, [C13/ax.md](../C13/ax.md) and [packet.md](packet.md) §10. Use a finite unramified extension H of $K=\mathbf Q_3(\zeta)$, and the convention $v(\lambda)=18$, $\epsilon^2=\lambda$, $v(\epsilon)=9$. The unramified additive character n sends arithmetic Frobenius to one. All estimates are in this normalization, including after base change.

Use a potentially good packet A as in C13/ax.md, with rational first kernel W, $d\lambda=\lambda D$ split integrally, special λ an isomorphism after relative Frobenius, and $\bar D$ defined over $\mathbf F_3$. We work in the integral λ-source coordinates
$$
                    X=(g-g^{-1})/(2\epsilon)
$$
of that note, so that the λ-kernel point $Z_w$ has coordinates $\epsilon w/2$ using signed representatives. Write N for the untwisted first matrix digit. At a common twist C the digit is $N^C=N+\tau I$, with the convention of the packet. Write $N^C_{\rm val}$ for its coefficient of the valuation character associated to a uniformizer in a Kummer basis of $H^\times/H^{\times3}$, all other members being units. We use the three-kernel extensions $g_2$ of g of C13/ax.md §1. Define
$$
                  g_2=g\,(h_2\circ[\lambda]),\qquad B=dh_2 .
$$
Here the coefficient depths of $h_2-1$ are at least three. We use g and $g_2$ in one fixed common good field after untwisting throughout the computation. Twisted Galois descent includes the deck factor.

## 1. A first unramified row with nonzero unit movement

Suppose $N^C_{\rm val}\bar D$ is diagonalizable over $\mathbf F_3$ and
$$
                       N^C_{\rm val}\bar D w=0.                \tag{1}
$$
Then $wn$ belongs to the **pure** first local Kummer space of the twist. We give the details since a first digit on w need not vanish, even on inertia.

On the depth-nine closed ball introduce the coordinates
$$
                  F(P)=\frac{g_2(P)-g_2(P)^{-1}}{2\epsilon^2}.
$$
These give an isometric parameter of the ball with its depth shifted down by nine. Indeed in $z=X(P)/\epsilon$ the contribution from $h_2([\lambda]P)$ is a power series with positive-depth coefficients and zero constant, since $[\lambda](\epsilon z)$ has coefficients of depth at least 27. This last bound follows from the linear and Frobenius-cubic description, using odd parameters. The other terms yield z. The inverse exists by strict contraction over any sufficiently large finite field. This assertion concerns the ball only.

For group elements σ acting by twisted descent, one has
$$
 \sigma F(P)=F(\sigma P)-\lambda N^C_\sigma\bar D
        \left(F(\sigma P)-F(\sigma P)^{(3)}\right)
                      \pmod{v>18}.                             \tag{2}
$$
Here and below coefficients multiplying λ need only be read on reduction. Indeed the transformed three-characters differ by products of the original characters composed with λ with exponent matrix $-N^C_\sigma$. This follows by composing with the inverse action on the three-kernel. The convention on g is that its cyclotomic character is trivial on $G_H$. The remaining unit factors through $[3]$, so its value differs from one in depth at least 45 on this ball. For $Q=\sigma P$ with $X(Q)=\epsilon z$ one has
$$
  [\lambda]X(Q)=\epsilon^3 D(z-z^{(3)})\pmod{v>27},
  \qquad g_2([\lambda]Q)=1+\epsilon^4D(z-z^{(3)})\pmod{v>36}.
$$
These follow from the source expansion of C13/ax.md §3, including at the endpoint of depth nine. In the second formula the $h_2$ factor has depth at least 48. Taking odd parts and dividing by $\epsilon^2$ proves (2).

Work first over the unramified cubic $H_1/H$. Choose $\bar z$ in its residue field with $\bar z^q-\bar z=1/2$, where q is the residue field cardinality of H. Such a choice exists by trace zero. We construct a point P over $H_1$ with $F(P)\equiv \bar z w$ on reduction. For an initial approximation take
$$
       F(P_0)=z w+\sum_u(\sqrt[3]u-1)c_u,\qquad
       c_u\bmod\mathfrak m=N_u^C\bar D w(\bar z-\bar z^3)
$$
with z and $c_u$ lifted over $H_1$, and u running over the unit members of the basis, reduced to principal units by Teichmüller cubes. For $\sigma\in G_{H_1}$ one has $\sigma\sqrt[3]u-\sqrt[3]u\equiv-\lambda [u](\sigma)\bmod v>18$. Thus (1) and (2) give $v(X(\sigma P_0)-X(P_0))>27$. In particular also $v(\sigma P_0-P_0)>27$ for the formal difference. All data belong to one finite Galois extension.

The cocycle $\log(\sigma P_0-P_0)$ is a Lie coboundary $\sigma b-b$ by additive averaging. There is an $H_1$-fixed Lie vector $b_0$ with $v(b-b_0)>9$. Indeed the orthogonal-basis argument of C13/ax.md §2 applies to the twisted tangent space itself. In the normalized higher-character frame the action is a diagonal common tame factor $\epsilon/(\sigma\epsilon)$ times $I-\lambda N^C_\sigma\bar D$ modulo depth greater than 18. Correct unit terms and diagonalize the valuation term as there, retaining the common tame factor among the diagonal characters. The proof now uses [Le Borgne, Théorème 1.7, case m = 0](https://arxiv.org/pdf/0901.0682#page=6) with loss 18 for each coefficient in the orthogonal basis. The hypothesis of the scalar theorem follows from the uniform bound strictly above 27 on the differences. Hence $P=P_0-\exp(b-b_0)$ is fixed over $H_1$ with the claimed reduction.

For arithmetic Frobenius φ the difference $\phi P-P-Z_w$ has depth strictly greater than nine by (2) and the choice of $\bar z$. Its trace to H is zero since $3Z_w=0$. In this logarithmic ball it is a coboundary under the unramified group with a primitive on the same ball, by the trace-one version of additive averaging. Explicitly take a unit-integral trace-one element of $H_1$ and use its conjugates as the weights on the cocycle. The weights preserve all depths. Subtract this primitive to obtain
$$
               p\in A_C(H_1),\qquad \phi p-p=Z_w,\qquad
               X(p)/\epsilon\equiv\bar z w\pmod{\mathfrak m}.
                                                               \tag{3}
$$
Then $[\lambda]p\in A_C(H)$ has first cocycle $wn$ as asserted.

## 2. The second inertia readings along an unramified column

Suppose in addition that C is a unit, w is a majority column with $Dw=w\bmod\lambda$, $N_\sigma w=0$ on inertia, and $N_{\rm val}\bar D$ is diagonalizable over $\mathbf F_3$. Then p in (3) may be chosen so that the second cocycle on inertia for $[\lambda]p$ equals w times the corresponding scalar second cocycle for an actual scalar point with first n. This assertion does not require $N_\phi w=0$.

Apply (3) first on the scalar E, obtaining $p_E$ with the stated Frobenius difference. Over $H_1$ the untwisted first digit N kills w. Thus C13/ax.md §§1–2 give an $H_1$-rational tangent map L intertwining deck, with $L=w\bmod v\ge18$. Put
$$
               y=\exp_A(L\log_E[\lambda]p_E).
$$
The input has depth at least 27. Its logarithm differs from the input in depth at least 45, by iteration of $[\lambda]$ or the integral power series of C13/ax.md §3. Likewise for the output. Thus $X(y)=w X_E([\lambda]p_E)\bmod v\ge45$. The same congruence holds for $[\lambda]$ applied to the formal point with coordinates $w X_E(p_E)$. Indeed at depth nine the expansion there gives $\lambda D X-DX^{(3)}$ modulo depth at least 45, and $Dw-w$ has depth at least 18. By logarithmic division of their difference there is a point $p_0$ with
$$
              [\lambda]p_0=y,\qquad
              X(p_0)=w X_E(p_E)\pmod{v\ge27}.                 \tag{4}
$$
It is defined over $H_1$ since y has zero first Kummer there by C13/ax.md §3 and the first kernel is rational.

Moreover $\phi p_0-p_0-Z_w$ has depth at least 27. To see this, apply (2) to $p_0$ and to $p_E$. In using F rather than $X/\epsilon$, the difference of the two normalizations matched by w has depth at least twelve and in fact at least eighteen. Indeed
$$
                       Bw-wB_E=0\pmod{v\ge9}
$$
by C13/ax.md §1, and $[\lambda]p_0=w[\lambda]p_E\bmod v\ge45$ in coordinates. Thus the $h_2$ contributions have differences of depth at least 36 before dividing by $\epsilon^2$. The same holds for $\phi p_E$ at this precision when applying w. The nonlinear terms of the odd group law and $Z_w$ contribute only in depth at least 27 in X. This proves the bound by (2) modulo depth at least eighteen, without requiring Frobenius to fix L. As in §1 correct by an unramified trace-one primitive of depth at least 27. We obtain p satisfying (3) and the second congruence of (4).

Choose $[\lambda]d=p$, $[\lambda]d_E=p_E$. In their respective integral source coordinates these have depth at least three and
$$
                      X(d)=w X_E(d_E)\pmod{v\ge9}.             \tag{5}
$$
In fact applying the λ expansion at depth three gives $\lambda D X-DX^{(3)}$ modulo depth at least 27. After multiplication by D and subtraction the difference in (5) would have its cube as unique least term below that cutoff if its depth were less than nine. This uses $Dw-w=0\bmod v\ge18$ and the factor three on the mixed cubes.

Consider the componentwise ratios
$$
                        R_i=g_{2,i}(d)/g_{2,E}(d_E)^{w_i}.
$$
They are one modulo depth at least eighteen. For g this follows from (5) and the odd-coordinate definition. For $h_2([\lambda]d)$ use $Bw-wB_E=0\bmod v\ge9$ and (4) for p. Terms at least quadratic in $X(p)$ have depth at least 21. Consequently $\sigma R_i/R_i=1\bmod v>18$ for all inertia σ since even the boundary valuation is that of $\lambda$ in H. Under transformation of the two $g_2$ lists the factors through $[3]$ are negligible as $[3]d=-[\lambda]p$ has depth at least 27. The remaining correction factors are the powers of $g_2([\lambda]\sigma d)=g_2(p)$ from (2), and similarly for the scalar. Through depth eighteen these coincide after applying w since
$$
           N_\sigma^C w=\tau_\sigma w,\qquad
           g_2(p)=1+\epsilon w X_E(p_E)\pmod{v>18}.
$$
Thus the ratios of the eigenfunction readings on $\sigma d-d$ and the scalar counterparts on $\sigma d_E-d_E$ agree through depth eighteen. More precisely these differences are λ-kernel points by (3), and translation multiplies the readings by their character values on those points. These values are cube roots of unity separated in exact depth eighteen. They must agree after applying w. This proves the second inertia assertion.


## 3. Nonunit coefficients and the additional residue direction

Return to the ramified short movement of positive.md §8. Use the fixed tilted plane $f',U',V$ there with $w=U'$ and $\beta'=\beta+k\alpha$ unramified. We use the simultaneous true Kummer comparisons of the tangent inputs, so $\alpha,\beta'\in\mathscr D(C)$ in the full scalar first space. Here $H=K$ or its unramified quadratic. Assume C has valuation prime to three. Then $\beta'=0$, since a nonzero unramified character pairs nontrivially with C. The first movement on w is therefore zero. In particular C13/ax.md applies to the fixed w over **K**, before choosing H and C. In checking its valuation hypothesis observe that the valuation matrix is zero at $h=0$ and supported just on e at $h=1$, with e a residual eigenvector. Thus $w\mathscr D(C)$ belongs to the pure local first image.

We need the following more precise test in the case of an actual true lift with first $f'\alpha$ to be tested on $w\mathscr D(C)$. Namely for a spanning set of $a\in\mathscr D(C)$ choose true packet lifts with first $wa$ and write $b_f$ for their $f'$ second coefficient. It is an additive character since the $f',U'$ entry of the first action vanishes. We claim
$$
                         \operatorname{inv}_H(\alpha\cup b_f)=0.
                                                               \tag{6}
$$
The lift with first $w\alpha$ is supplied by the actual mark, up to sign and a genuine V adjustment. Its $f'$ second entry is a scalar second over zero, so lies in $\mathscr D(C)$. For $w\tau$ use the kernel division of $Z_w$. Its $f'$ second entry is the $f',U'$ entry of the untwisted second action and is additive over $\mathbf Q_3$ in the additive convention, so its cup with $\alpha$ vanishes already by local duality there. Indeed in this entry the scalar quadratic and scalar times first terms vanish, and the remaining untwisted entry has additive sign since both plane signs are equal and the power of λ is even. Equivalently use the division-row provision of packet.md §10. The two classes $\alpha,\tau$ suffice over K.

Over the unramified quadratic the remaining generator requires a separate argument. We give details which avoid assuming that C descends. In ordinary λ-depth, so $v_K(\lambda)=1$, the scalar near-zero samples have initial grade $j\equiv-v_K(C)\bmod3$, $j=1$ or 2, and with the parameter exhaust $\mathscr D(C)$ by scalarcluster:main. Since $\alpha$ is of grade one, $j=1$. Write
$$
                     C=C_0+\delta
$$
in the invariant and trace-zero parts under $\theta\in\operatorname{Gal}(H/K)$, with $C_0$ represented by $c_0\in K$. Then $\delta$ is represented by a unit of depth **at least two**. Indeed take the scalar unit rows $[1-s]$ with $c\,s(s-1)$ a cube and $v_K(s)=1$. For each leading residue one can choose such a sample. Through grade two the logarithmic expression
$$
                \log(1-s)\equiv -s-s^2/2
$$
here means the truncated formal logarithm in the group of principal units modulo depth three, with denominators only 1 and 2. Upon putting $t=s(s-1)$ the quadratic term vanishes modulo depth three, as shown by $s=-t+t^2+O(t^3)$, hence $-s-s^2/2=t-3t^2/2+O(t^3)=t\bmod\lambda^3$. Thus the row with a given leading residue has fixed second reading, linear over $\mathbf F_3$ in that residue. More explicitly $t=z^3/c$ has valuation one, and the cube of the principal-unit part of z is one modulo depth three. The grade-two part relative to its Teichmüller leading term is determined by the relative grade-one part of c. Teichmüller sums contribute no correction at relative grade one since 3 has depth two. The same rule holds for any linear combination. A grade-one $\alpha$ descending from K has nonzero rational grade one and rational second reading. Consequently the relative grade-one part of c is rational, proving the claim on $\delta$.

Take compatible representatives $c=c_0 u$ with $u\in 1+\lambda^2\mathcal O_H$. Choose z giving a near-zero sample $s_0(s_0-1)=z^3/c_0$ with trace-zero nonzero leading residue on $s_0$; this is possible since residual cubing is bijective. Make the same choice on c with this z, obtaining s. Use also the samples with $\theta z$ in both equations. Let $x_0$ be the difference of the first and second scalar points on $C_0$ and x the corresponding difference on C. Then $\theta x_0=-x_0$. Their first classes $a_0,a$ have the same trace-zero nonzero first grade. Together with C and $\alpha$ the latter a spans the scalar first space. The classes $a-a_0$ are unramified since $s-s_0$ has depth at least three, likewise for the second sample, and the first reading on differences may use $[1-s]$ up to the same sign.

Pass to $H'=H(\sqrt[3]u)$ and identify the twists by the indicated roots. In the normalization $v(\lambda)=18$ one has
$$
      v(x),v(x_0)\ge15,\qquad v(x-x_0)\ge27                    \tag{7}
$$
in good formal coordinates. Indeed in the scalar model C13/ax.md §3.1 a parameter near infinity is
$$
     Y/X=\epsilon\,\big(z/(\sqrt[3]c\,\sqrt[3]{-1/4})-1\big)/(s-1/2).
$$
Each numerator inside parentheses differs from the branch numerator by an element of depth six, and the difference of the corresponding ratios $z/\sqrt[3]c$ and $z/\sqrt[3]{c_0}$ has depth at least eighteen since $v(\sqrt[3]u-1)\ge12$. The denominators change only in depth at least 54. Subtracting the two samples cancels the branch and proves (7) by integrality of the good group law. These estimates also hold in the normalized integral scalar chart.

Now use the **same** K-rational tangent map L of C13/ax.md §2 for both twists and put
$$
             y=\exp_A(L\log_E x),\qquad
             y_0=\exp_A(L\log_E x_0).
$$
The map intertwines deck. In particular over $H'$ the difference $y-y_0$ is the logarithmic image of $x-x_0$ under L. The first cocycles are $wa,wa_0$ by that note, and $\theta y_0=-y_0$. Choose second cocycles on $y_0$ by taking the difference of corresponding divisions conjugate by θ. Their $f'$ reading $b_{f,0}$ has trace zero as a character. This can be seen by first taking the division on just the first sample minus its branch point. Its first cocycle is a multiple of w by the same logarithmic transfer. Its $f'$ second reading is additive, and the division on the full difference gives the corresponding difference of that character. Thus $\operatorname{inv}_H(\alpha\cup b_{f,0})=0$.

The comparison of §2 now applies directly to the difference over $H'$ from (7). More explicitly take $p_E$ over the unramified extension with $[\lambda]p_E=x-x_0$. Such a division is unramified because $a-a_0$ is unramified. It has depth at least nine since $x-x_0$ has depth at least 27. Equation (4) with $y-y_0$ on the right again gives the compatible p through depth at least 27. Here one needs no Ax estimate over $H'$ and no Frobenius correction: L is already defined and only inertia is being compared. The argument (5) and the ratios following it show the second $f'$ coefficient of this difference vanishes on inertia for this choice of division. Changing a first division by a kernel point changes the $f'$ second coefficient by a combination of $\alpha,\tau$ restricted to $H'$. Identifying the common twists can also shift a second coefficient by the corresponding first one, zero on the $f'$ entry. It follows for an arbitrary lift y as above that
$$
                b_f-b_{f,0}\in
                     \langle\alpha,\tau,\delta,n\rangle
                        \quad\text{over }H .
$$
Indeed after removing the first two terms the restriction to the inertia of $H'$ is zero, and the inertia quotient is detected by the Kummer class of u. Every term pairs trivially with $\alpha$: use scalar isotropy for $\tau$, trace zero for $\delta$, unit valuation for n. This proves (6).

In particular the computation only used a comparison of the **differences** of two twists after a local extension. The final Kummer test is over H and uses the original given coefficient. No replacement of that local coefficient in the initial global prescription is needed.
