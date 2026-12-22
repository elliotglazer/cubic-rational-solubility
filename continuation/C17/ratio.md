# C17. The branch-ratio obstruction in C21

This note records the analysis preceding C21's revised scaling argument in [secondary.md](../C21/secondary.md). The ratio test is **unnecessary** if that argument holds. Its failure in genuine families is useful when considering alternatives. No solubility counterexample is claimed.

Take $\delta_D=1,\ \delta_G=\chi$, and suppose H and $J_0$ have the same splitting field, different from that of G. Use $F=\mathbf Q(\zeta,\sqrt{\Delta_H})$, so all ordered labels of [picard.md](picard.md) §2 are in F. Number the pairs so that $x/y$ is a cube in F, possible by the comparison (4) in that note. Write the roots of H and G as
$$
 t_i=\zeta^i T+\zeta^{-i}T',\qquad r_i=\zeta^i R+\zeta^{-i}R',
 \qquad TT'=RR'=-1/(3p).
$$
Here $T^3=-U_+/p,\ T'^3=-U_-/p,\ R^3=-V_+/p,\ R'^3=-V_-/p$ by Cardano. Put
$$
 u=T/R,\quad v=T'/R,\qquad
 a=u^3=(1-x)/y,\quad b=v^3=(1-y)/x,\qquad
 f(X)=\frac{X-\zeta}{X-\zeta^2}.
$$
The classes of a and b are independent in $F^\times/F^{\times3}$. Their quotient is the H class and their product is $V_-/V_+$, the G class up to sign. The two cyclic cubic splitting extensions are independent by the assumed difference of the cubic closures and descent of their signs, just as in [singleton.md](singleton.md). Therefore $F(u,v)$ is the compositum of the two splitting fields over F. The identities
$$
 \frac{a-1}{b-1}=\frac{x}{y},\quad [p]=[a-1]-[ab],\qquad
 \rho:=\frac{t_0-r_1}{t_0-r_2}=\zeta f(u)f(v)
$$
follow by substitution. In the last one use $t_0-r_i=(T-\zeta^iR)(1-\zeta^{-i}T'/R)$.

**Stronger necessary condition.** If $\rho$ is a cube in $F(u,v)$ then $[p]\in\langle[ab]\rangle$ over F, even when both H and G are pure cubics. Indeed for $Z^3=\rho$, the independent rotations $\sigma_u,\sigma_v$ of u,v give
$$
 (\sigma_u Z/Z)^3=(a-1)/(u-\zeta)^3,\qquad
 (\sigma_v Z/Z)^3=(b-1)/(v-\zeta)^3.
$$
Consequently $[a-1]=[b-1]=i[a]+j[b]$. Both quotients $\sigma_u Z/Z,\sigma_v Z/Z$ have numerator a constant in F times $u^iv^j$ and respective denominators $u-\zeta,v-\zeta$. Commutativity on Z gives $i=j$, proving the claim.

**Example where every ratio is a cube.** Use the rational identity
$$
        f(X)f(Y)=f(X+Y)^3\qquad (X^3+Y^3=1)
$$
by substitution on the open of definition. Choose nonzero rational $P,Q,R_0$ with $P^3+Q^3=1+R_0^3$, and set $x=(Q/R_0)^3,\ y=(P/R_0)^3$. Then $a=1-1/P^3,\ b=1-1/Q^3$. The identity and $f(1/X)=\zeta^2/f(X)$ give
$$
         \rho=f(P)f(Q)\,\big(f(u+1/P)f(v+1/Q)\big)^3 .
$$
Take $P=1/9,\ Q=-10/9,\ R_0=-12/9$. Here $P+Q=-1$ gives $f(P)f(Q)=1$. Now $x=(5/6)^3,\ y=(-1/12)^3$ are distinct, avoid 0 and 1, and $x+y\ne1$. Moreover $a=-728\sim91,\ b=1729/1000\sim1729$ give independent cube classes already over $\mathbf Q$, by valuations at 7 and 19, and hence over F. All ratios with fixed t and two different r's are cubes by Galois conjugation and inversion. This example satisfies the extra normalized cube conditions in row I of [singleton.md](singleton.md). It is not asserted to have a geometric singleton. In particular one cannot simply replace C21's extra argument by an assertion that the branch-ratio switch is always available.
