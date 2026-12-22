# C06 AC. A split sextic with zero additional sign and ordinary pairing ranks

This is a local completion for the reflected frame with $d=-2$, $U=[-9]$ and $v_3(u)=2\bmod3$. The rational local character $w$ is ramified. Work at a supplementary place of the new base with
$$
 F=\mathbb Q_3(\sqrt[3]3,\zeta)=\mathbb Q_3(\theta),\qquad
       \theta^6=-3,\qquad \pi=\theta^3=2\zeta+1.
$$
The quadratic algebra over $F$ is split. Identify signs and ordinary characters by the first component. The residue field is $\mathbb F_3$. Use $U_i$ for the filtered **unit** classes at depths at least $i$, reserving $U$ without a subscript for the branch character. In $F$ we have $U=0$ and $u\in U_8$ since $3$ is a cube and $[4]$ has depth eight.

## 1. Statement

There are two-norm inputs of C08/result.md with $\gamma=0$ and fixed first norm satisfying $\mu_H=[-2H/3]=0$ already over $\mathbb Q_3$, with
$$
       W(T)=W(M_0)=W(c)=W(-c)=L=P_X=P_Y=U_5 .                 \tag{AC1}
$$
Here $P_X,P_Y$ are the pure first branch conditions. All spaces in (AC1) have dimension four. Consequently the scalar sign-minus-ordinary indices at this place are neutral, since $4-1-[F:\mathbb Q_3]/2=0$. The local pairing of C08/branch.md has **zero** rank on both sides. The top label $z=(-w,0)$ is admitted and the simultaneous lower condition of reversebridge:equal is satisfied with actual paired points.

The data persist for sufficiently small changes of the inputs, transporting the fixed models by near-one roots. This follows also directly from the finite residue tests below. The construction requires the indicated local position of the first norm input, not just its value as a cube class.

## 2. The local points

Use $\beta=(1+3\pi)/(1-3\pi)$. The two classes $[\zeta],[\beta]$ generate the rational ordinary space over $\mathbb Q_3$, respectively the ramified and unramified directions, as in C07 §4.1. Take
$$
     W=\zeta^e\beta^j,\qquad e=\pm1,\quad j\in\{-1,0,1\},
                \qquad [W]=w .
$$
Here $W$ without an argument is a representative of the character, separate from the scalar-space notation $W(T)$. On the first quadratic component choose
$$
     A=-\pi^3 W,\qquad H=\operatorname{Im}(A)=3\operatorname{Re}(W),
                  \qquad b=A/\bar A=-W^2 .
$$
This is the local value of $D(d')^3$ on the first norm input when $[D]=w-\gamma=w$. Its conjugate supplies the second component. One has $\operatorname{Re} W\equiv -1/2\bmod 9$: the correction from $\beta^{\pm1}-1$ to the real part is divisible by $\pi^4$. Hence $-2H/3\equiv1\bmod9$ is a cube over $\mathbb Q_3$.

Put
$$
       r=-1+\theta^2,\qquad R=(r^3-1)/(b-1),\qquad
       h_2=-\frac1{1-R},\qquad h_1=r^3h_2 .
$$
Then $(1+h_1)/(1+h_2)=b$. Take $h_1,h_2$ as the two actual paired ratios **before negation** of the second point. They give
$$
                  c=[h_2],\qquad M=[R]-c-[b],\qquad
                  M_0=M,\qquad T=M-u.
$$
In fact $[b]=-w$, $[h_2(1+h_2)]=[R]-c=M-w$ and the first product has class $M+w$. Since the ratio of the two $h_i$ is a cube and the ratio of their translates is exactly that of the fixed $A$ components, the direct inverse of C08 supplies a second variable $s$ with this same $A$. More explicitly take $Cs^3$ to have component ratio $r^3$, where $[C]=\gamma=0$. The two vector directions are independent since the translates are distinct, so solving the two scalar coefficients necessarily gives the displayed ratios. The root of the paired tangent quotient can be chosen as $r$. This specifies only its product convention.

Set $C_*=\theta^3/(1-R)$, which is a unit representing $c$. The computations in §4 give
$$
                  \mathrm{depth}(W)=7,\quad
           \mathrm{depth}(C_*)=\mathrm{depth}(M)=5.
$$
In particular $T$ has depth five as well. These depth statements also follow by the cube peeling described there. The split scalar group of any label at depth five is $U_5$. Indeed its dimension is four by local CM duality. The torsion label supplies grade five. Write $C_0$ for a representative with $v_F(C_0-1)=5$. For $Z=\theta,\theta^2,\theta^3$ use the small root $X$ of $X(1-X)=C_0 Z^3$ and the ratio $H_*=X-1$. The values $[1-X]$ give grades $7,8,9$ respectively. For the first two this follows from the principal correction $3Z$ after removal of the cube of the small-root series at $Z$, as in X §3. At grade nine it follows directly from $-Z^3$ in the trace quotient. The same calculation works with $C_0^{-1}$. These four classes span $U_5$. This proves the scalar part of (AC1), including the companion and omitted conditions.

## 3. The mixed branch and the lower comparison

Let $E=F(\alpha)$ with $\alpha^3=C_*$. Write $C_*=y^3 C_0$ and $\alpha=y\alpha_0$. Use the tangent and displacement conventions of C27/local-branches.md and C07/zero.md §2. The restriction of $U_5$ to $E$ is the entire grade-at-least-$25$ subgroup. More precisely the depths in $E$ of the restrictions of a basis of base classes modulo $c$ are
$$
 \begin{array}{c|rrrrrrr}
 \text{base element}&\theta&1+\theta&1+\theta^2&1+\theta^4&
                         1+\theta^7&1+\theta^8&1+\theta^9\\\hline
 \text{depth in }E&8&11&14&20&25&26&27 .
 \end{array}                                                        \tag{AC2}
$$
These follow from the restriction formula of C27 or the finite test below. The only restriction kernel is the line of $c$ by Kummer theory. In particular grade seventeen **cannot** be the leading grade of a restricted base class.

On the small-root points for the two labels $C_0^\sigma$, $\sigma=\pm1$, form
$$
                   f_\sigma(Z)=
          \frac{1+\zeta^2 X-\pi\alpha_0^\sigma Z}{X}.
$$
On a combination of points write $f_\sigma$ multiplicatively, meaning its class. For each common scalar value $1+\theta^k$, $k=7,8,9$, choose the unique combination of the three small-root points on each side giving that value. In the table below $d_k$ is the depth of the product of the two tangent classes for this common value. Since all $d_k\ge25$, (AC2) proves that these three values lie in the second branch projection by the mixed test of C27, recalled in X §3. The remaining generator $c$ is there by torsion. Hence $P=U_5$ by cross duality. Indeed $P$ contains the common scalar group, and the second projection is its annihilator. This proves (AC1) and gives the top class because $w\in U_5$.

For the lower lift choose the combination on the negative label with scalar value $W$. Its ternary boundary $wR_0+pT_E$ on the negative CM factor gives the required actual branch lift by C07/zero.md §2. On restriction to $E$ the lower character $p$ is the corresponding $f_-$ class up to the common choice of sign of the torsion bases. Replacing the CM kernel coordinates or the root of $C_*$ can add a multiple of the top class, in $\operatorname{res}U_5$. For $k_*$, the sum of the paired lower entries with the second point negated, use the first inverse of C27 on the two ratios. With $q_1=r\alpha/\theta$ and $q_2=\alpha/\theta$ we have $q_i^3=-h_i$. Thus its restriction to $E$ is, up to the fixed sign conventions,
$$
                   K_*=\frac{A_*(q_1)}{A_*(q_2)},\qquad
                   A_*(q)=\frac{q-\zeta}{\zeta q-1}.
$$
Each kernel offset adds a multiple of a paired label $M\pm w$ in $U_5$.

Write $p_*$ for the tangent class just computed. The last four table entries are the depths of $p_*,K_*,p_*K_*,p_*/K_*$. A depth of 28 means trivial.
$$
\begin{array}{cc|ccc|ccc|rrrr}
 e&j&d_7&d_8&d_9&\multicolumn{3}{c|}{\text{coefficients giving }W}
       &p_*&K_*&p_*K_*&p_*/K_*\\\hline
  1&-1,0,1&26&25&26&1&1&0&17&17&25&17\\
 -1&-1,0&25&25&26&2&1&0&17&17&27&17\\
 -1&1&25&25&26&2&1&0&17&17&28&17
\end{array}
$$
The actual sum $p+k_*+wc$ is a base character by the differential identity in reversebridge. Its last product cochain vanishes on $E$. Consequently the relative sign giving depth seventeen is excluded by (AC2), regardless of the initial torsion conventions. The other sign gives a class in $\operatorname{res}U_5$. Since $c$ itself belongs to $U_5$, the actual base discrepancy lies in $U_5=W(M_0)$. Take the opposite omitted lift to absorb it. This proves the full local lower matching.

## 4. Finite verification

The standalone [neutral_check.py](neutral_check.py) verifies the table using no external packages. Its six cases and the basis and depth tests are assertions; the printed output is recorded in [neutral_check.txt](neutral_check.txt). Here are reproduction details.

In a field with residue field $\mathbb F_3$ and uniformizer $\varpi$, take out the valuation modulo three. For a unit $x$ start $y$ at its residue lift $\pm1$. While $l=v(x-y^3)$ is divisible by three and smaller than $3v(3)/2$, add $\varpi^{l/3}$ times the residue of $(x-y^3)/\varpi^l$ to $y$. The first failure is the class depth. At the endpoint the cube map on the leading digit is zero since the field contains $\zeta_3$ and the residue degree is one. Above the endpoint every unit is a cube. The stopping depths are therefore $9,27$ in $F,E$. This elementary algorithm also selects $C_0$ and $y$.

Use the basis $1,\theta,\ldots,\theta^5$ with $\theta^6=-3$. For $u_*=(C_0-1)/\theta^5$, a uniformizer of $E$ is $\rho=\theta^2/(\alpha_0-1)$ with
$$
          \rho^3=u_*^{-1}(\theta-\theta^5\rho-\theta^3\rho^2),
$$
an Eisenstein equation. All tangent computations are performed with unit denominators by removing powers of $\rho$ first. The table is evaluated at coefficient precisions $3^{14}$ and $3^{21}$. For the precision bound, the smallest base precision is $84$ in $F$. The selection of $C_*$ loses three places and the calculation of $u_*$ a further five. The extended ring therefore begins with at least $3(84-8)=228$ places. The largest numerator or denominator valuation stripped in the displayed extended ratios is below $35$ by a checked bound. Subsequent cube peeling uses only leading residues through $27$, so all tests are strictly below retained precision. The repeated higher-precision computation is an independent guard against truncation errors, not a substitute for the precision bound.


## 5. A common second direction

Here is the precision needed when using this completion with the family of C07/affine.md. As in C08/mwlocal.md normalize the first norm to $h=-1/2$, possible over $F$ since $3$ and $-2\operatorname{Re} W$ are cubes. This replaces $A$ by a scalar multiple and keeps $b$. Write $A=a+\pi h$ for the earlier first component, with its mate distinguished by the bar on the split quadratic algebra. The sign $\pi$ here is $2\zeta+1$, and the normalization used in C08 may replace $\theta$ by $-\theta$. Let $A'$ denote the fixed second norm input, so $P=\operatorname{Im}(A')$. After normalization of the norm-one coefficients,
$$
              h_1=\frac{h A'_1}{\bar A P},
              \qquad h_2=\frac{h A'_2}{A P}.
$$
This follows from $B=AA'$ and $N(t)^3=N(A)$.

For several first directions $A_i=a_i+\pi h$ with the same scalar Kummer class, suppose $v_F(a_i-a)\ge10$ and $A_i/A$ and their mates are cubes. Use the same $A'$ for every one of them. Then the paired ratios, each of valuation $-3$, change by relative units of grade at least seven. Their classes do not change by the cube hypothesis. In the translates $1+h_i$ the relative change, divided by the same cube, has depth at least $7+3=10$, hence is a cube. Thus all the labels $c,M,T,M_0$ are unchanged.

The corresponding first roots $q$ of valuation $-1$ may be changed to $q'$ with $v_F(q'/q-1)\ge3$ in the extended valuation. Indeed a cube root of a base unit of depth at least seven must itself have depth at least three after residue normalization, since below three cubing triples the depth. Other choices differ by a cube root of unity of depth three. By the exact fractional-linear difference in $A_*(q)$ the valuation of $A_*(q')/A_*(q)-1$ is at least $3+3+1=7$. This gives depth at least $21$ over $E$. The branch lift $p$ can be kept since the labels are unchanged. The base discrepancy is still a character, so (AC2) upgrades this last estimate to depth at least $25$ over $E$. It is still correctable by $U_5$. Thus every such first direction works with a single second direction, even at the split place where estimates from the nonsplit cubic alone need not hold. Obtaining the stated bound on $a_i$ from prescribed global point classes is a separate question; see the split calculation of C08.
