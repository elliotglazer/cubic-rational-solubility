# C06 X. Equal scalar conditions with a nonzero pairing on the fixed character

This is a local construction for $d=-2$, $u$ of rational three-adic valuation two modulo three, and $w_3$ ramified. It includes $u=U=[-9]$. It uses the CM formulas of C07 §§2,4.1, the mixed displacement calculation of C27 `local-branches.md`, C08 `branch.md` and the explicit restriction formula in C27 `uniform.md` §2. Their conventions are recalled below. All assertions are local. In particular this construction does not include the global output selection or the simultaneous spin comparison.

**Claim.** A split completion of absolute degree twenty-four admits $\gamma=0$ and actual paired points satisfying all upper and lower requirements. It has
$$
 W(c)=W(-c)=L,\quad \dim L=13,\qquad
 \dim P=23,\qquad w\in P\setminus L ,
$$
where $P$ is the pure first branch group. The local alternating form of C08 on $P$ has radical $L$, so the fixed class $w$ permits a nonzero row. In fact the whole first projection of the branch is complementary to any possible lower obstruction in the sense of (X4) below. This improves [W](donor.md) by removing **all** discrepancy between the individual scalar groups and their sum.

## 1. Parameters

Let $\pi=2\zeta+1$, where $\zeta$ is a primitive cube root of unity. Use the unramified extension of degree four of $\mathbb Q_3(\zeta,\sqrt[3]4)$, denoted $F$. Define
$$
 \theta=\pi/(\sqrt[3]4-1),\qquad
 \theta^6+9\theta^4+3\theta^2+3=0,\qquad D=\pi/(-\theta^3).
$$
Indeed $(\sqrt[3]4-1)^3+3(\sqrt[3]4-1)^2+3(\sqrt[3]4-1)=3$ gives $\pi=-(\theta^3+3\theta)/(1-\theta^2)$, and squaring gives the displayed Eisenstein polynomial. Thus $\theta$ is a uniformizer, $v(3)=6$ and
$$
        3=-\theta^6D^2,\qquad D=1+\theta^2+O(\theta^6).
$$
Both signs are identified with cube classes. Then $[D]=[\pi]=U=u$ since $4$ is a cube. The fixed class $w$ has a representative
$$
                   W=1+\epsilon\theta^5+O(\theta^6),\qquad \epsilon=\pm1 .
$$
In fact $\zeta-1=-\pi\zeta^2$, so divide $\zeta$ by $(1+\theta)^3$ before raising to $\epsilon$. The extra unramified factor of $w$ contributes only at depth nine. The residue field is $\mathfrak f=\mathbb F_{81}$. Denote its absolute trace by $\operatorname{Tr}$. We use the standard filtration by unit depths: the nonzero graded pieces consist of one full copy of $\mathfrak f$ at each of $1,2,4,5,7,8$ and the trace quotient at nine. This follows by expanding principal unit cubes with $3=-\theta^6D^2$. At grade nine the leading cube terms are $t^3-t$. Units at depth ten are cubes. Write $U_i$ for the corresponding filtered groups of classes.

Choose an unramified integer $V$ whose residue $v$ has $K=v^3$ nonsquare and $\operatorname{Tr}K=0$. For example take $v=t$ in $\mathfrak f=\mathbb F_3[t]/(t^4+t+2)$. Put
$$
 \kappa=V^3\theta^4-V\theta^6+O(\theta^8),\qquad C=1+\kappa,\qquad c=[C].
$$
The higher terms are free. Set
$$
             T=[-C\kappa],\quad M=T+U,\quad M_0=T-U,\qquad \gamma=0.
$$
The companion has ratio $-C$, and the omitted test is trivial. On the two paired components take
$$
             H_\sigma=-1-\kappa D W^\sigma,\qquad \sigma=\pm1 .
$$
Then $[H_\sigma]=c$. Indeed
$$
       (-H_\sigma)/C
          \equiv 1+V^3\theta^6 - V\theta^8+
                       \sigma\epsilon V^3\theta^9\pmod{\theta^{10}} .
$$
Dividing by $(1+V\theta^2)^3$ leaves the trace-zero last digit. This proves the claim. Also $[H_\sigma(1+H_\sigma)]=M+\sigma w$. Use the negative of the second point in the convention of reverseconic. The product of the two $1+H_\sigma$ is a square, and the ratios differ, so both the conic inverse and the fixed-character two-norm inverse of C08 are available. These are actual paired points.

## 2. The two scalar spaces

For $H=V_0^3(1+s)$ with $v_F(s)=b$ the label is computed by
$$
  \frac{H(1+H)}{V_0^3}-(1+V_0)^3
       =-3V_0(1+V_0)+(1+2V_0^3)s+V_0^3s^2.              \tag{X1}
$$
The two labels $C^{\pm1}$ start with $\pm K$ at grade four. A nontrivial scalar value for either label must be a unit, since positive and negative valuations of $H$ give label valuations $v(H)$ and $2v(H)$ respectively. Inverting $H$ if necessary, take $V_0$ integral. For $b<4$ the computations of P §1 apply directly to (X1): only $b=2$ could give grade four, with $V_0\equiv1$ and square leading coefficient up to a sign. Both signs of $K$ are nonsquare, since $-1$ is a square. For $b=5$ the possible lower label grades are $b-3l$ for $l>0$, never four. If $b=4$, residue $V_0\equiv-1$ gives a lower grade or a nonunit label, and residue one cannot give grade four. At any other residue, the factor of $s$ after division by $(1+V_0)^3$ is a cube modulo $\theta^6$ by the identity $1+2V_0^3\equiv(1-V_0)^3\bmod 3$. The label has zero digit at five, so $s$ does also. Comparisons here modulo cubes are legitimate because a unit cube starting strictly above grade three cannot have a digit before grade six.

It follows that both scalar groups lie in
$$
            L=\{[1+\lambda\theta^4+O(\theta^6)]:
                               \lambda\text{ an unramified integer}\}.
$$
The latter has dimension $4+4+4+1=13$ over $\mathbb F_3$ using grades $4,7,8,9$. Each scalar image has dimension $1+[F:\mathbb Q_3]/2=13$ by local CM duality. Thus both are exactly $L$. The flex values obey the same condition. In particular $w\notin L$.

## 3. Determining the second branch projection

Let $I=\operatorname{pr}_2 W_B$ over $F$, so $I=P^\perp$ by cross duality. The local calculation of C07 §4.1 identifies $L$ as the radical of the alternating form on $P$, and $L\subset P$. In particular $I\subseteq L$. Let $E=F(\alpha)$, $\alpha^3=C$, $\xi=\alpha-1$. Use the integral valuation on $E$, with $v_E(\xi)=4$. For $0<b<4$, restriction has depth $R(b)=10+3b$. Above four the formula is $18+b$, and at four the lower bound is $22$. A nonunit base class of valuation $4l$ modulo three, $l=\pm1$, restricts to grade ten. Indeed $\kappa^l/\xi^{3l}=1+3l\xi\alpha/\kappa+\cdots$ and all restricted unit classes have strictly higher grade. These are the elementary restriction calculations of C27 §2.

For $y\in L$ choose scalar points on both twists with first value $y$. Write $H_\sigma,Z_\sigma=\alpha^\sigma Z_{0,\sigma}$ for their coordinates on the common model, $X_\sigma=1+H_\sigma$. The product
$$
    \prod_{\sigma=\pm1} f_R(H_\sigma,Z_\sigma),\qquad
                    X f_R(H,Z)=1+\zeta^2X-\pi Z                \tag{X2}
$$
is a base class after restriction to $E$. Its class modulo $\operatorname{res}_E L$ is the mixed obstruction to $y\in I$, by C27. Indeed the middle displacement sum is a character. Changing the points by $\lambda$-multiples changes the sum by the two scalar values, and any remaining multiple of $c$ after restriction can be corrected by a kernel offset. The base middle character itself lies in $P$: apply the triple difference to the geometric image of the opposite pair of $\lambda^3$ divisions as in C27 `unadjusted7.md`. Its connecting displacement is the pure first vector with that middle sum.

**Grade four.** Write $y=[1+s]$, $s$ of leading coefficient $K r^3$ at four. We can ignore $r\in\mathbb F_3$ in this calculation because $c$ itself lies in $I$ by the torsion column $(U,c)$. Otherwise write $H_\sigma=V_\sigma^3(1+s)$. The leading comparison of (X1) gives residues
$$
        \overline V_+=(r-1)/(r+1)=v_0,\qquad \overline V_-=v_0^{-1}.
$$
Indeed $V_\sigma$ must be a unit with residue different from $\pm1$. The excluded nonunit possibilities give leading coefficient $\pm K$. The residue of $Z_{0,\sigma}$ is $-\overline V_\sigma(1+\overline V_\sigma)$, by taking the unique residue cube root. In (X2) the denominator $X_\sigma$ has class $-y$ over $E$. The ground-field numerator with $\alpha^\sigma$ replaced by $1$ differs from the unit cube $(V_\sigma-1)^3$ at depth at least three, so its restricted depth is at least twenty-two. The perturbation from $\xi$ gives at grade thirteen
$$
  2\pi\xi\,\frac{v_0(1+v_0)}{(v_0-1)^3}
        \quad\text{in leading terms},
$$
a nonzero constant in $\mathbb F_3^\times$ times $\pi\xi(r^3-r)$. Thus this grade-four class fails the mixed test. Furthermore the resulting classes in $P$ have leading grade one, with coefficients ranging over
$$
                         K\{r^3-r:r\in\mathfrak f\}.             \tag{X3}
$$
To see the scaling, a base element $1+A$ of grade one restricts with grade-thirteen leading term $3A\xi/\kappa$. This follows by writing its first term as a cube times $\kappa$, choosing the leading cube coefficient by perfection, and expanding $\xi^3=\kappa-3\xi\alpha$ in the approximating cube. The next terms cannot affect that leading coefficient by strict increase of $R$. Since the leading coefficient of $\pi/\theta^3$ is $-1$, comparison gives (X3) up to one nonzero prime-field scalar. Therefore in $I$ the grade-four image is exactly the line of $c$.

**Grade seven.** Let $x(u)$ be the small root of $x(1-x)=u$. For a scalar point take
$$
       Z_{0,\sigma}=\theta z_\sigma,\qquad
       X_\sigma=x(C^\sigma Z_{0,\sigma}^3).
$$
The class of $1-X_\sigma$ has grade-seven coefficient
$$
                     -\overline z_\sigma-\sigma K\overline z_\sigma^3 .
$$
Indeed dividing by $(1-x(Z_{0,\sigma}))^3$ removes the lower terms by the power-series cube comparison, leaving $3Z_{0,\sigma}-\sigma\kappa Z_{0,\sigma}^3$ through grade seven. The residue maps are additive bijections, since $\pm K$ are nonsquares. To realize an arbitrary common value one can adjust terms of grades eight and nine by points with $Z_{0,\sigma}=\theta^2 z$ and $\theta^3 z$ respectively. In the first case the leading digit is $-\bar z$ and in the latter the trace of $-\bar z^3$. These adjustments do not affect the next calculation.

In (X2) the ground-field terms have depth at least three after removing the denominator class, hence restricted depth at least twenty-two. The $\xi$ perturbation has grade sixteen with coefficient proportional to $\overline z_+-\overline z_-$. This is nonzero for a nonzero common grade-seven residue, since the two residue maps agree on the same argument only at zero. Higher adjustments have $\xi$ perturbations of grade at least nineteen. Thus $I$ has no grade seven.

**Grades eight and nine.** Any element of $I$ of depth eight annihilates (X3). The pair on grades one and eight is, up to a unit, the trace of the product of coefficients. For example apply the Steinberg identity of U to $1+x\theta,1+y\theta^8$: the first new entry has last digit $-xy$ and the second valuation one. An unramified character evaluates nontrivially on a uniformizer, giving the assertion. Since the image of $r^3-r$ is the trace-zero space, the possible grade-eight coefficients in $I$ are contained in $\mathbb F_3 K^{-1}$. Grade nine occurs in $I$: take the same $Z_0=\theta^3 z$ on each side with nonzero trace of $\bar z$. The two scalar classes coincide and are unramified. In (X2) the ground-field terms start at depth six or later, so restrict to depth at least twenty-five. The terms linear in $\xi$ cancel to the same precision, since $Z_0$ is common; the quadratic error has grade at least $9+9+8=26$. Hence the middle character is a restriction from $U_7$ after adjustment by $c$, and the mixed test vanishes.

This proves $2\le\dim I\le3$. The alternating form on $P/L$ gives even dimension there, so $\dim I=3$ and $\dim P=23$. The possible grade-eight line is attained. Since $w$ has depth five, it annihilates all of $I$ above depth four. It also annihilates $c$ by the same last-digit Steinberg test and $\operatorname{Tr}(\epsilon K)=0$. Therefore $w\in P\setminus L$, as claimed.


## 4. Automatic lower comparison

We have the stronger transverse condition
$$
                               W(M_0)\cap I=0 .                 \tag{X4}
$$
Since $P=I^\perp$ and $W(M_0)$ is its own orthogonal, this gives $P+W(M_0)=H^1(F,\mu_3)$. Thus the initial lifts at $\gamma=0$ can be adjusted to satisfy reversebridge:equal with arbitrary paired offsets, using only the pure first opposite branch changes and the omitted-axis changes.

To prove (X4), a nonzero common value $y$ must have depth four. Indeed $M_0$ has valuation one modulo three, so its nonzero unit depths are $1,4,7$ by the scalar ratio test. The branch rules exclude the first and last. Replacing $y$ by its inverse if necessary, write
$$
               y=[S],\qquad S=C(1+R\theta^8+O(\theta^9)).
$$
This is possible since the leading class is a multiple of $c$ and subtracting $c$ gives depth at least eight. By §3, $\bar R$ is a multiple of $K^{-1}$.

The scalar condition gives a ratio $-1+X$ with $[1-X]=y$ and $[X]=M_0-y$. Therefore
$$
              X=-\kappa D^{-1}(C/S)v_1^3
$$
for some unit $v_1$ of residue one, forced by the grade-four comparison. Write $v_1=1+u_1\theta+O(\theta^2)$. Since $D^{-1}=1-\theta^2+\theta^4+O(\theta^6)$, one obtains
$$
 \frac{1-X}{S}\equiv 1-V^3\theta^6
        +V^3u_1^3\theta^7+(V^3+V-R)\theta^8\pmod{\theta^9}.
$$
This must be a cube. The leading correcting cube is $(1-V\theta^2)^3$, of grade-six coefficient $-K$ and grade-eight coefficient $v$. There is no possible grade-seven change and no additional grade-eight change. Hence $\bar R=K$, impossible since $K^2\notin\mathbb F_3$. Indeed an element whose square belongs to $\mathbb F_3^\times$ has order dividing four and is a square in $\mathfrak f^\times$. This proves (X4).

## 5. Optional common scalar tests

Write $X_T=W(T)$ and $X_0=W(M_0)$ locally, the same spaces on both signs at this split completion. With a suitable choice of $V$ and of the free terms of $\kappa$, there is a class $y$ of depth one in $X_T\cap X_0$ either
* in $P$ but outside $L$, or
* outside $P$.

These options are separate choices of local profile. Both admit zero local cup tests against $w,U,u$. This is useful when adding the common selector sites of C08. The assertion does not say that both lines are simultaneously realized in one profile.

Take a nonzero $a\in\mathfrak f$ with
$$
                            a^2=1+v^{-2}.
$$
Such choices occur with either $\operatorname{Tr}(a/K)=0$ or $\operatorname{Tr}(a/K)\ne0$. In the polynomial basis $(1,t,t^2,t^3)$ above, examples $(v,a)$ respectively are $((0,2,1,0),(1,1,2,2))$ and $((0,1,0,0),(1,0,2,1))$. They are directly checked in [wild_check.py](wild_check.py).

Represent $T$ by $A=-C\kappa\theta^{-3}B^3$ with the leading residue of $A/\theta$ chosen to be $a$. Choose $X=x(A)$ as before. Then $y=[1-X]$ belongs to $X_T$, of grade-one coefficient $-a$. It suffices to find a unit $v_1$ for which
$$
             \frac{1-XD^{-1}v_1^3}{1-X}
                     =1+\frac{X}{1-X}(1-D^{-1}v_1^3)
                                           \quad\text{is a cube}.    \tag{X5}
$$
Indeed $X'=XD^{-1}v_1^3$ then gives the same scalar class on the omitted axis.

Use unramified integer lifts for all leading coefficients in what follows. The first three coefficients of $A$ are $a,0,-a/v^2$ modulo the residue field, because the principal part of $B^3$ above its residue cube has depth at least three. Those of $X/(1-X)=A+2A^2+5A^3+\cdots$ are $a,-a^2,-a/v^2-a^3$. Write $v_1=1+c_1\theta+c_2\theta^2$. Choosing $\bar c_1^3=-a$ kills the fourth digit of (X5). The third digit is $a$ and the fifth is $a^3-a-a/v^2=0$. Thus (X5) can be divided by a cube to reach depth at least six. Divide also by a grade-two unit cube to remove grade six. The coefficient $c_2$ is still free since it first enters (X5) at grade seven by $-a\bar c_2^3$. Choose it to remove that grade, including the effect of the first cube.

Finally multiply $\kappa$ by $1+\lambda\theta^5+\mu\theta^6$. This is within the allowed precision of §1. It changes $A$ at grades six and seven, hence (X5) at grades eight and nine with successive nonzero multipliers $a$. Choose $\lambda$ to remove the eighth digit and $\mu$ to remove the ninth. Subsequent terms are cubes. This proves (X5).

To prescribe the cup tests, choose the grade-one digit of $B$ first. It changes $y$ at grade four by an arbitrary coefficient. Thus one may annihilate $w$ of depth five by the complementary-grade trace test. The final adjustment of $\kappa$ leaves this unchanged. In fact $y$ annihilates $U=u$ automatically by membership in $X_T\cap X_0$, since each contains its torsion label and $T-M_0=U$.

Since $y$ annihilates $c$ by the companion condition and has unit valuation, its only remaining test for $P$ is the grade-eight direction of $I$. This is exactly $\operatorname{Tr}(a/K)$ up to a nonzero scalar. Its depth one excludes $y$ from $L$. This establishes the two variants.
