# An obstruction at the second letter on the inner-defect donor

Use the signed adjusted frame of §103, the order-nine graph of §102 and the deep paired gaps with external $g$. Assume the restrictions at three are
$$
              \alpha\in\mathbf F_3^\times[\zeta],\quad
              \beta=0,\quad \rho=0.
$$
These are the remaining ramified data in C29/reciprocity.md when there is no exceptional tame third reading. Use $K=\mathbf Q_3(\lambda)$, $\lambda^2=-3$, $\zeta=(-1+\lambda)/2$, $\pi^3=\lambda$, $H=K(\pi)$, $D_0=\mathbf Q_3(\pi^2)$. Write $v(\pi)=1$, even in extensions of $H$. The two gaps have $v\ge18$ and opposite cube classes $\pm h$ proportional to $\alpha$. Write $C=1+\pi^8$ for the coefficient in the scalar evaluation $z^3=Ct(t-1)$. We use multiplicative notation for coefficients and additive notation for their classes. The two signs of cube classes under $\pi\mapsto-\pi$ are denoted by superscripts $+,-$, with additive characters corresponding to the minus sign.

**Claim.** The first-space calculation of C18/five.md does give a missing direction on $f$, with zero excess. However, the second $g$-coordinate of the mark cannot be matched at this coefficient. This prevents its use in either terminal method. The obstruction holds over every odd unramified extension of the specified field. An auxiliary third-letter calculation is included for possible changes of the coefficient.

## 1. First spaces and the signed frame

Write $D=\mathscr D(C)$, $D_\pm=\mathscr D(Ch^{\pm1})$, with $h$ also denoting a representative of the gap class. By C18/five.md
$$
  D=\mathscr D(C^{-1})=\mathcal U_5,\quad
  D^+=\langle\tau\rangle,\quad
  D^-=\mathcal U_5^-,\quad
  L=(e+f)D_+ +(e-f)D_-+gD
$$
up to the order of $D_\pm$. Here the displayed equality for $D^+$ is for residue degree one, and $\tau=\pm[C]$ is the first scalar digit and $\mathcal U_j$ denotes classes of units one to depth $j$ or higher. Both inner spaces contain $\mathcal U_7$, hence $\alpha,\tau$. The only anti-invariant grade below five is grade one. Indeed the valuation is invariant, and grade three is removed by a cube.

Let $q_C$ be the scalar action and $R=q_C^{-1}R_P$ the normalized threefold action. The latter is independent of $C$. In the adjusted frame,
$$
 (R-1)g=\lambda^2(eb+f\beta)+\lambda^3(eB_e+fB_f+g\psi)
                                      \pmod{\lambda^4}.
$$
Here $b=0$ at three. As in C14/wild-change.md §3, at the reference coefficient $1$ the divided $g/\lambda^2$ torsion has first middle $b$ in $\langle[\zeta],U\rangle$ over $K$, a space entirely of additive characters, whereas $b$ is odd. Also $\psi|_K$ is a multiple of $[3]$ by C29/wild.md §4 and C29/reciprocity.md. It vanishes over $H$ since $\pi^6=-3$. Thus the $g$ column and row of $R-1$ vanish modulo $\lambda^3$, using orthogonality for the row, and the diagonal vanishes modulo $\lambda^4$.

We recall the internal disk observation of alocal:deep in the depth normalization used here. The same observation will be used over $H(\sqrt[3]h)$. For the rows furnished by the two inner disks the second $g$-coordinate in the cochain frame is unramified. In any fixed frame this adds a fixed linear combination of the first inner coordinates. To check the observation, take differences with $T=t_i+(t_j-t_i)u$ for integral $u$. These give all the internal classes by the elliptic disk calculation. To see the sufficiency of integral $u$, the transformation $u\mapsto1/(1-u)$ preserves the coefficient up to a cube and changes the evaluated class by the coefficient. That class and zero occur at the ends of the disk by approximation. The external factors on the disk are cubes. In the sum on either pair, the mutual $D_{ij},D_{ji}$ of scalarkummer:coord contribute via the identity that
$$
           D_{ij}+D_{ji}+(a_i-l_{ij})(a_j-l_{ij})
$$
is constant, as in alocal:beta. Together with the square and linear terms this leaves only a function of $a_i+a_j$, fixed in the disk. On each cross pair with external index first the exponent of $U$ in scalarkummer:coord is zero. The variable $\xi$ can be taken one to depth at least twelve by the gap bound. In $L(\xi)=(1-\zeta\xi)/(1-\zeta^2\xi)$ at $\xi=1$ the relative loss is at most three, so the change is trivial on inertia. Indeed depths greater than nine are cubes by the logarithm, and depth nine is killed by unramified extension. For the latter use $1+\lambda t$ and the separable residual equation $t^3-t$. The reversed cross terms are constant on inertia by the same two-cochain identity. These choices of roots are compatible, as the internal pair absorbs the product constraint.

The linear change from the cochain frame is the one in alocal:deep because the labels are the same, the roots are taken coherently and the coefficient does not enter the geometric splitting. The $e$-term was removed there. The $f$-term may be removed by averaging the conjugate statements. For the use over $H$ this gives the second $g$-reading in $D$ for every lift over an inner first row, since changing the lift adds a first Kummer on $g$. For the later use over $H(\sqrt[3]h)$ we need only specific disk lifts over pure $f x$. For these it will suffice even to allow a multiple of $x$ in addition to an unramified class.


## 2. The scalar second coordinate at opposite coefficients

Put $M=H(\sqrt[3]h,\sqrt[3]C)$. The classes which vanish on $G_M$ are precisely $\langle\alpha,\tau\rangle$. We first choose scalar lifts at $C,C^{-1},1$ with the same first letter $\alpha$, and compare their second coordinates $S_+,S_-,S_0$ on $G_M$.

For $B=C,C^{-1},1$ take
$$
                T_B=\frac{1+\sqrt{1+4z^3/B}}2,\qquad v(z)=1,
$$
using the root near one and the same $z$ for all three. We may arrange $[T_1]=\alpha$. Indeed
$$
 \frac{T_1}{(1+z)^3(1-z^2)^3}
      =1+\pi^6 z\pmod{\pi^{10}},
$$
by expanding $T_1=1+z^3-z^6+2z^9+O(\pi^{12})$ and using $\pi^6=-3$. The digits of $z$ at one, two and three give all the digits at seven, eight and nine, with the first nonzero. The other two $T_B$ agree with $T_1$ to depth at least eleven, so have the same class. Use these points minus points sufficiently near infinity. For the latter choose $T$ of large negative depth with $[T]=[B]$, so $BT(T-1)$ is a cube. Then the two first entries agree, and the $L(\xi)$'s at these points equal their common limiting value modulo cubes. The limit is a power of $\zeta$, a cube over $M$.

All label and section characters vanish on $G_M$ for these differences. In particular the second entries in scalarkummer:coord there are just signed sums of Kummer characters of $L(\xi)$. On the scalar curve the arguments for the two ordered pairs are
$$
                      w_B=\sqrt[3]{T_B},\qquad
       w'_B=-z B^{-1/3}/w_B=\sqrt[3]{1-T_B}.
$$
Choose the roots with $w_B/w_1$ one to depth at least five, and the two roots of the opposite coefficients inverse to each other. These are compatible with the product constraints for the corresponding scalar sections. The root $w_1$ satisfies $v(w_1-1)=1$ by cubing, and $v(w'_1)=1$.

For $w=w_1$, write $w_C=w(1+u)$, $w_{C^{-1}}=w(1+v')$. The two errors have depths at least five and
$$
          (1+u)(1+v')=1+O(\pi^{13}).
$$
Indeed the analytic expansion of $T_B$ in $z^3/B$, with integral coefficients, gives $T_C T_{C^{-1}}/T_1^2=1+O(\pi^{19})$. The first-order errors in the two coefficient inverses cancel modulo depth sixteen, and $v(z^3)=3$. Taking the near-one cube root loses six. For $w=w'_1$ the analogous errors have depths at least $8/3$ and the product bound remains thirteen, because the factors $B^{-1/3}$ cancel.

For both choices of $w$,
$$
             \frac{L(w(1+u))L(w(1+v'))}{L(w)^2}
                                      \in M^{\times3}.                 \tag{1}
$$
To check this write $A_j=\zeta^j w/(1-\zeta^j w)$. The ratio is
$$
       \frac{1-A_1(u+v')+A_1^2uv'}{1-A_2(u+v')+A_2^2uv'} .
$$
For $w=w_1$ the $A_j$ have depth $-1$ and the difference has depth one. The denominator is a unit, $u+v'$ has depth at least ten and the ratio is one to depth at least ten. For $w=w'_1$ the $A_j$ have depth one and difference of depth four. Both $uv'$ and $u+v'$ have depth at least $16/3$, so the ratio is one to depth at least $4+16/3>9$. This proves (1) in both cases.

At the first letter the two classes at $0,1$ are $\alpha,-[B]-\alpha$. Thus the projected vector is $(1,-1)$ times $\alpha+[B]/2$. Subtract the extra multiple of $[B]$ by the divided first-kernel torsion. Its second coordinate on $G_M$ is zero. Indeed the first two digits of the action there are the same as for the reference curve, and the second reference digit is a multiple of $[\zeta]$ by C29/wild.md §1. After identifying the first letter with $\alpha$, (1) therefore proves
$$
                     (S_++S_-)|_{G_M}=2S_0|_{G_M}.                   \tag{2}
$$
Here the lifts are the ones just chosen. The comparisons of cochain frames use the same unit on the two layers by the deck operator. Splitting changes add first-coordinate terms that vanish on this subgroup.


## 3. A grade-four obstruction

On the reference curve the divided generator of the $\lambda^2$-kernel gives a lift with first letter a nonzero multiple of $[\zeta]$, second a multiple of $[3]$, by C29/wild.md §1. The latter is zero here. But $S_0$ for the specific section in §2 need agree with zero only modulo $\mathscr D_H(1)$, which contains classes outside $D$. We show
$$
                        S_0|_{G_M}\notin D|_{G_M}.                    \tag{3}
$$

Put $J=H(\sqrt[3]h)$. On $G_J$ the scalar second coordinate $S_0$ of §2 is, up to a nonzero scalar, the class of $L(w'_1)$. Indeed all the characters in the point evaluation are zero there, so that the two ordered $D_{ij}$'s change oppositely by the two-cochain identity. The projection onto the scalar kernel therefore reads either one up to a unit. At the near-infinity section the limiting value is already a cube over $J$. In the valuations of $H$,
$$
     L(w'_1)=1+\frac{\lambda z}{w_1+\zeta^2 z}
             =1+\lambda z-2\lambda z^2+O(\pi^6).                     \tag{4}
$$
Here $w_1=1+z+O(\pi^2)$ by the expansion of $T_1$, so all displayed digits before depth six come from $H$. In particular the leading digit at four is nonzero.

For clarity this digit does survive modulo cubes after adjoining the root. Choose $h'=1+b_0\pi^7+O(\pi^9)$, $b_0=\pm1$, generating the line of $h$, as in C18/five.md. The element $\omega=(\sqrt[3]{h'}-1)/\pi^2$ is a uniformizer of $J$. From the cubic equation we get
$$
     \omega^3-\pi^2\omega-\pi^4\omega^2=b_0\pi+O(\pi^3),
       \qquad \pi=b_0^{-1}\omega^3-b_0^{-3}\omega^7+O(\omega^9).
$$
Write the right side of (4) as $1+a\pi^4+c\pi^5+O(\pi^6)$ with $a$ an unramified unit and $c$ any unramified digit. Dividing by any class of $D=\mathcal U_5$ just changes $c$ and higher digits. On substituting for $\pi$, the expansion becomes
$$
      1+a b_0^{-4}\omega^{12}+c b_0^{-5}\omega^{15}
          -4a b_0^{-6}\omega^{16}+O(\omega^{18}).
$$
The twelfth and fifteenth digits can be removed by a cube, with no effect on digit sixteen because $v_J(3)=18$ in uniformizer units. The sixteenth digit is nonzero and cannot be removed. Since $C$ is one to depth twenty-four in $J$, passing to $M=J(\sqrt[3]C)$ cannot kill this class. This proves (3). The argument works over arbitrary unramified extensions for which $D=\mathcal U_5$, since their residue fields are perfect.

## 4. Reading the threefold section

Take the same $T=T_{C^{-1}}$ on the threefold. Indeed the paired factors agree relatively to depth at least fifteen with $T,T-1$, respectively, and $T(T-1)=C z^3$. Hence the four factors times the coefficient give a cube. For the near-infinity section take $T$ of sufficiently large negative depth with $[T]=-[C]$. The four first classes are duplicated from the scalar curve at $C^{-1}$. After projection off constants the vector is the outer axis times $\alpha-[C]/2$, using the axes with the same duplicated normalization. Adjust by the divided $g$-torsion just as in §2 to achieve $g\alpha$. This does not change the second $g$-coordinate on $G_M$, by the agreement of the $g,g$ entry through two digits.

On $G_M$ the internal ordered terms sum to a constant on each pair by the same two-cochain identity. Every cross term is the scalar one. In fact before root extraction the ratio of the two inputs agrees to relative depth at least fifteen. After root extraction this is at least nine. On $w_{C^{-1}}$ the relative difference of the two $L$-values then has depth at least $9+3-2=10$, and on $w'_{C^{-1}}$ it has depth at least $9+3+1=13$. One may choose the coherent roots, since their product times the coefficient root gives a rational cube root of the product on the curve. Rotating any individual root makes no difference on $G_M$ by the $U$-identities in scalarkummer:coord. The infinity section again has constant limiting $L$-values modulo cubes. Thus each label has two copies of its scalar external term. Relative to the first-letter identification, the threefold second $g$-entry is $2S_-$ on $G_M$.

Every other threefold lift with first letter $g\alpha$ differs on that second $g$-entry by a class in $D$. This follows by division of the difference, using that the first-space projection is $gD$. The scalar lift with first letter $\alpha$ likewise has second entry fixed modulo $D$. But
$$
               (2S_- - S_+)|_{G_M}=-2S_0|_{G_M}
                                      \notin D|_{G_M}
$$
by (2) and (3). This is exactly the claimed obstruction to the mark, after the harmless common negation of the first letter. It uses no requirement on the second $f$-entry or on the middle. In particular changing $y$ cannot repair it. The calculation persists for every coefficient of depth at least eight with both $\mathscr D(C)$ and $\mathscr D(C^{-1})$ contained in $\mathcal U_5$.
