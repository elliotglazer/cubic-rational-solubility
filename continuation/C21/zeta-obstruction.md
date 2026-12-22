# A local obstruction to the rotation substitution

This note concerns the proposed alternative [C30/moving-zeta.md](../C30/moving-zeta.md) with a geometric labelling degree of $3^8$. The construction actually used in [moving.tex](moving.tex) has geometric labelling degree $3^{12}$ and avoids this obstruction.

**Claim.** Assume the independent signs and classes of [moving.tex](moving.tex) and let $n=v_3(h)\ge2$. Write $F=\mathbf Q(\sqrt{-3MD})$, $K_0=F(\zeta)=F(s)$. Let $k/F$ have degree prime to three and retain the nontrivial quadratic sign, and put $K=kK_0$. The nondegenerate rotation substitution with $j\in K^\times$, $\bar j=-g/j$, $t\in k^\times$,
$$
       h_c=\zeta t\frac{j-c}{j-\zeta^2c},\qquad X^3=D h_c
$$
cannot make all twelve inverse triangle fields kill the column character. This includes the possibility that the orientation of the column labelling is chosen separately on each orbit.

## A necessary diagonal equation

Use $W_i=Z_i$ from the four-block formula in [moving-blocks.tex](moving-blocks.tex). For $c^3=W_i$, the target field $K(c)$ is cyclic cubic, with $\sigma c=\zeta c$. Since the column character remains nonzero there, the required condition is
$$
       x^3=\zeta t_i\frac{j-c}{j-\zeta^2c},\qquad
       x\in K(c),\quad t_i=t/D^{q_i},\quad q_i\in\{0,1\}.
$$
Indeed adjoining one inverse root has degree at most three, so its Kummer class must equal $[D]$ or $-[D]$. The norm of x is $\zeta^{b_i}t_i$, $b_i\in\mathbf F_3$. The block paired by conjugation has the same $q_i$ and the opposite $b_i$, by the equivariance of $h_c$. Changing the cube root does not change its norm.

Put $U=x^2\sigma^{-1}x$. Then
$$
 \frac{U}{\sigma^{-1}U}
  =\frac{x^3}{N x}
  =\zeta^{1-b_i}\frac{j-c}{j-\zeta^2c}.
$$
Thus $U=\lambda c^{1-b_i}(j-c)$ for $\lambda\in K^\times$. Taking norms gives
$$
                       [j^3-W_i]=(b_i-1)[W_i] \tag{1}
$$
in $K^\times/K^{\times3}$. In particular this requirement does not depend on either orientation or t.

## The place above three

Choose the embedding where $s$ is near 2. Since $MD/9\equiv1\bmod3$ this embedding takes $s$ to $\mathbf Q_3$, with $v(s-2)=3n-1$ by $8Hs=(2s-1)(2-s)$, normalizing $v(3)=1$. Select a completion $B$ of K over this place of $K_0$ whose degree over $\mathbf Q_3(\zeta)$ is prime to three. There is one since the total relative degree is prime to three. Write $\Lambda=v(B^\times)$. This is $\frac1e\mathbf Z$ with $2\mid e,\ 3\nmid e$.

With the formulas in [moving-blocks.tex](moving-blocks.tex) one has
$$
  W_4=h^3 W_3,\qquad v(W_3)=4-3n,\qquad v(W_4)=4,
$$
and
$$
 W_3\sim3,\qquad D\sim9,\qquad
 \frac{W_1}{W_3}=\frac{s(s+1)(2s-1)}2
                       \in9(1+9\mathbf Z_3).
$$
Here $\sim$ denotes equality modulo cubes. Indeed $W_3=R_*(2s-1)/(8Hs^3)$ and $v(R_*)=3$. All units in $1+9\mathbf Z_3$ are cubes. In particular $W_1$ is a cube locally.

Neither $v(W_3)$ nor $v(W_4)$ belongs to $3\Lambda$. At either index, (1) forces $b_i=1$ if $3v(j)<v(W_i)$ and $b_i=-1$ if $3v(j)>v(W_i)$. The two indices are paired by conjugation, since $\bar W_3=-g^3/W_4$. Thus
$$
                     v(W_3)<3v(j)<v(W_4).
$$

## Comparing two cube tests

Let $z^3=3,\ c_3^3=W_3,\ c_4=h c_3$, all in $B'=B(z)$. Then
$$
             u=j/c_3,\qquad v_0=c_4/j
$$
have positive orders $r,d$ with $r+d=n$. In the quotient of value groups $v(B'^\times)/\Lambda$ one has $r\equiv2/3,\ d\equiv1/3$. In particular the two orders differ and d cannot equal $2/3$.

The quotient of the two label equations must be a cube in $B'$, since $D$ becomes a cube there. This quotient is
$$
   P=\zeta\frac{1-u}{1-\zeta u}\frac{1-\zeta^2 v_0}{1-v_0}.
$$
Put $\pi=\zeta-1$, of order $1/2$. From $\pi^2=-3\zeta$ one obtains
$$
        (1-\pi/z+z)^3=\zeta-\pi z^2+\text{terms of order }>7/6.
$$
Consequently the discrepancy $P/(1-\pi/z+z)^3-1$ has order
$$
                           \tfrac12+\min(2/3,r,d) \tag{2}
$$
unless $r=2/3$ and the initial terms of $z^2+u$ cancel. Indeed the factors of $P/\zeta$ differ from 1 by $\pi u/(1-\zeta u)$ and $(1-\zeta^2)v_0/(1-v_0)$, with $(1-\zeta^2)/\pi\equiv1$ in the residue field.

Suppose $r=2/3$. Then $j^3/W_1$ is a unit, and (1) with $i=1$ shows that $j^3/W_1-1$ is a cube in B. Write $a^3=j^3/W_1$, $b^3=a^3-1$. If b were a unit then
$$
                  (a-b)^3=1-3ab(a-b)
$$
would be a cube differing from 1 by a term of order one, impossible in B. Indeed for a cube differing from 1 by order less than $3/2$ that order must be three times the order of its cube root minus one, by expansion and reduction to characteristic three. This excludes order one since $1\notin3\Lambda$. It follows that $j^3/W_1\equiv1$ in the residue field. Since $W_1/(9W_3)\equiv1$, one gets $u/z^2\equiv1$ there. There is no cancellation.

Thus (2) holds in every case. This order is less than $3/2$ and lies outside $\Lambda=3v(B'^\times)$. Applying the same elementary test for cubes near 1 over $B'$ gives a contradiction. This proves the claim.
