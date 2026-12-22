# C12. A cubic divisor system for the remaining search

Assume the fixed twist of [support.md](support.md), the labels in [gluing.md](gluing.md), and the principally polarized, geometrically Eisenstein-simple Picard case of [evaluation.md](evaluation.md). No Sha assumption is needed here. This gives four equations in seven scalar variables over $K$, plus one cube test in a field of bounded degree over $K$, exactly for the following sufficient target:

* The mixed class is realized by an actual point of $W(K)$.
* For some such point and the two fixed elliptic points, the scalar $d$ in gluing.md (13) with $a=0$ belongs to $D_0$.

The first condition alone is equivalent to just the four equations on the indicated open set. This target would give the original $\eta$ Kummer by (13), but solvability of the system remains open. The equations are a reduction of the remaining task, with no new field-coupling or rank assumptions hidden in their sufficiency.

## 1. Four equations

Use $L(T)=\prod_{i=1}^4(T-t_i)$ with $(t_1,t_2,t_3,t_4)=(x,y,0,1)$, so $Y^3=aL(T)$ on the curve. Let $p_i=P_{t_i}-P_\infty$. Choose $a_i\in K^\times$ corresponding to the four projections $\beta(X_W,p_i)$, in the normalization in which the Kummer coordinate is $T-t_i$. In the sum-zero four-space with form minus the dot product we have $e=(1,-1,0,0)$ and $r=\pm(1,1,-1,-1)$, since the direction of norm $-1$ perpendicular to $e$ and to the complementary norm-one direction is this partition. Thus for suitable representatives $R,C_1$ the four $a_i$ can be taken as
$$
               (R/C_1,\ R C_1,\ R^{-1},\ R^{-1}).                    \tag{26}
$$
Here $[C_1]$ represents $c$ and $[R]$ represents $\mp\psi$ for the indicated sign of $r$, under the common identification of the additive and cube-class conventions for the pairing. This follows from $\beta(X_W,p_i)=-(X_W)_i$.

Write $d_i=1/L'(t_i)$ and let $z_i,u_0,u_1,u_2$ be the seven variables. Form
$$
      q(T)=\sum_i d_i a_i z_i^3\,\frac{L(T)}{T-t_i},\qquad
      H(T)=u_0+u_1T+u_2T^2.
$$
The equations are
$$
 \boxed{\qquad \sum_i d_i a_i z_i^3=1,\qquad
           \operatorname{rem}_q(H^3-aL)=0 .\qquad}                  \tag{27}
$$
The remainder is three scalar equations, since the first equality makes $q$ monic of degree three. Require $z_i\ne0$ and $q$ squarefree. Equivalently solve just the first equation for the $z_i$ under the open conditions and ask whether $aL(\theta)$ is a cube in the cubic étale algebra $K[\theta]=K[T]/q$. The norm of this element is automatically a cube:
$$
               N(aL(\theta))=a^3\prod_i a_i z_i^3 .
$$
Thus it is the **actual cube in the algebra** that remains to be forced, even after the norm condition is met.

Indeed (27) gives the divisor with three points $(\theta,H(\theta))$, counted over all embeddings of the cubic algebra, less $3P_\infty$. This is rational. Its four Kummer projections are $q(t_i)=a_i z_i^3$ modulo cubes, by the evaluations $T-t_i$ as in evaluation.md §2. The sign from switching $\theta-t_i$ to $t_i-\theta$ and the leading coefficient at the pole with multiplicity three are cubes. The first-kernel classes $p_i$ span, so the class is exactly $X_W$.

Conversely if $X_W$ is realized, a realizing point is nontorsion by gluing.md §1. The subgroup $\lambda^2 W(K)$ is then Zariski dense: the connected part of its Zariski closure is a positive-dimensional abelian subvariety stable under the Eisenstein action, hence all of $W$. Thus even in any fixed coset modulo $\lambda^2 W(K)$ we can choose a point in a prescribed nonempty Zariski open, keeping its first and second Kummer classes unchanged. By Riemann–Roch the generic degree-three divisor class on the genus-three curve has a unique effective representative: the exceptional classes have $K_C-D$ effective of degree one and therefore dimension at most one. In the symmetric cube the conditions of distinct finite $T$-values avoiding all branches are dense open. Consequently we may choose a rational effective representative of the class shifted by $3P_\infty$ having these properties. Its $T$-values give the monic $q$, and interpolation of $Y$ at the three roots gives $H$ over $K$. The Kummer projections give $q(t_i)=a_i z_i^3$ with rational $z_i$, forcing the displayed interpolation and (27). This argument justifies the open conditions even if a first realizing point happened to lie on the exceptional locus.

## 2. One further evaluation

Let $F/K,\ G_+,G_-,G_W$ be exactly as in evaluation.md. Put $C_E=G_+(P_+)G_-(P_-)$, evaluating on degree-zero divisors. The additional test is
$$
       \boxed{\quad C_E\,N_{F[T]/q\,/\,F}
                     \big(G_W(\theta,H(\theta))\big)\in F^{\times3}.\quad}       \tag{28}
$$
Here evaluate $G_W$ via the substitutions of evaluation.md §2. Restrict to points avoiding its poles and zeros. This open condition costs nothing by the same density argument, taking all conjugates if necessary. The omitted value at $P_\infty$ for the mixed divisor occurs with multiplicity three and hence disappears modulo cubes, using a leading coefficient if needed. Formula (25) proves the equivalence with the stated target. Changing the mixed point by $\lambda^2 W(K)$ in the open-set argument preserves $d$: use the same division cocycle after adding a rational point to a second division.

Neither imposing (28) nor the first part of (27) turns the norm identity into the required cube in the cubic algebra. Any solution method must address this remaining condition for the same twist and labels.


## 3. A single cubic resolvent and the scalar needed from the elliptic twist

There is a useful exact elimination of the three $u_i$. Write $P=L(\theta)$ in the cubic algebra and suppose its three geometric values $P_1,P_2,P_3$ are distinct and nonzero. This too is an admissible dense open in §1. Put
$$
 Z=\prod_i z_i,\qquad S=\operatorname{Tr}(P)/Z,\qquad
 T_0=Z\operatorname{Tr}(P^{-1}) .
$$
Then $\prod P_j=Z^3$. The following test, allowing adjustment of one $z_i$ by a cube root of unity, is equivalent to the second part of (27) under a generic trace condition:
$$
 \begin{gathered}
 \text{find }\xi\in K,\qquad
       \xi^3=(3\xi+S-3)(3\xi+T_0-3),\\
 m=3\xi+S-3\ne0,\qquad \boxed{\quad a Zm\in K^{\times3}.\quad}      \tag{29}
 \end{gathered}
$$
In particular the first equation depends only on the divisor abscissae and the chosen norm root, and the second line gives exactly the required scalar class.

For necessity choose $H$ as in (27), avoiding zero trace $\sum_j H_j=0$, with $H_j$ its three values. The open condition on trace is nonempty since one can vary the three points independently. Multiply one $z_i$ by a cube root of unity to arrange $\prod_j H_j=aZ$; this does not change $q$. Set $v_j=H_j/\sum_i H_i$, $m=1/\prod_j v_j$ and $\xi=\sum_j1/v_j$. Then
$$
     \sum v_j=1,\qquad
     m\sum v_j^3=m-3\xi+3=S,\qquad
     \frac{1}{m}\sum 1/v_j^3=\frac{\xi^3}{m}-3\xi+3=T_0.
$$
Also $aZm=(\sum H_i)^3$, proving (29).

Conversely, given (29), use the roots $v_j$ of
$$
                   v^3-v^2+(\xi/m)v-1/m=0 .
$$
The three elements $mv_j^3$ have product one, sum $S$ and inverse sum $T_0$ by the same identities. Hence their multiset is exactly the three $P_j/Z$. Distinctness makes the matching unique, therefore Galois-equivariant. This identifies the $v_j$ with a single element $v$ of the original cubic étale algebra, satisfying $P=Zm v^3$. A cube root of $aZm$ times $v$ gives $H$ by interpolation.

The resolvent has an explicit discriminant. Put $A=S-3,\ B=T_0-3$; its cubic is $\xi^3-9\xi^2-3(A+B)\xi-AB$. Direct expansion gives
$$
 \operatorname{disc}_{\xi}=-27\big(S^2 T_0^2-4S^3-4T_0^3+18ST_0-27\big)
             =-27\,\operatorname{disc}\big(X^3-SX^2+T_0 X-1\big).
$$
Thus over $K$ its discriminant has the same square class as that of $q$, since the three $P_j/Z$ are distinct and are permuted exactly as the three roots of $q$. This is a genuine remaining cubic choice, even over a field which already contains $\zeta$.


## 4. Alternative elimination by two norm equations over a quadratic field

For a squarefree $q$, put $M=K(\sqrt{\operatorname{disc} q})$, using $M=K$ when the discriminant is square. Then $A=M[T]/q$ is cyclic cubic étale: it is either a cyclic cubic field or a product of three copies of $M$, with $\sigma$ cycling the geometric factors. Let $N$ be the norm to $M$. All operations below after the construction of $A$ are field operations, linear algebra, and cube tests **in $M$**. There is no distinctness or trace assumption on the values of $P=L(\theta)$, apart from $P$ being a unit.

For each of the three choices of $Z$ with $Z^3=N P$, put $u=P/Z$. Solve
$$
          \sigma h/h=u,\qquad
          m^3=N h,\qquad
          \sigma r/r=h/m,\qquad
          a ZN r\in M^{\times3}.                                    \tag{30}
$$
Here $h,r\in A^\times$ and $m\in M^\times$. For the first equation use **any** solution by Hilbert 90, found by linear algebra; if the cube test on $N h$ succeeds, try all three $m$. For each, the third equation again admits a solution by Hilbert 90, and any such $r$ works equally well. Hilbert 90 in the split product follows by writing the three component ratios successively.

Success in (30) for at least one of these choices is equivalent to the remainder condition in (27). In fact
$$
             P=Z\,\frac{\sigma^2 r\cdot r}{(\sigma r)^2}
               =\frac{ZN r}{(\sigma r)^3}.
$$
Thus (30) yields a cube root of $aP$ in $A$. Since $[M:K]\le2$, restriction of cube classes from $K[T]/q$ to $A$ is injective by the norm, proving sufficiency. A root can be descended explicitly, since for a root $U$ over a quadratic extension the element $aP/N_{A/(K[T]/q)}(U)$ is a root downstairs. Conversely suppose $H^3=aP$ in $K[T]/q$. Take $Z=N H/a$. Then $h_0=\sigma^2 H/H$ has $N h_0=1$ and $\sigma h_0/h_0=u$. Hence the chosen $h$ equals $m h_0$ for some $m\in M^\times$, one of the tested cube roots. Take $r_0=1/(\sigma^2 H)$, so $\sigma r_0/r_0=h_0$ and $a Z N r_0=1$. Any other solution for $r$ differs by an $M^\times$-scalar, which changes its norm by a cube. This proves necessity.

A scalar-free test for the first part is also immediate. There is a $Z$ for which $N h$ is a cube if and only if $P$ is a scalar times a cube in $A$, equivalently $\sigma P/P$ is a cube in $A$. The forward implication follows from the displayed formula. For the converse, if $c_0^3=\sigma P/P$, then $(P c_0^2 \sigma c_0)^3=N P$, so $P c_0^2 \sigma c_0\in M^\times$ when $A$ is a field. Applying $\sigma$ gives $N c_0=1$. When $A$ is split one may choose the three roots componentwise so that $N c_0=1$. Thus $c_0=\sigma H/H$ and $P/H^3$ is scalar. The same necessity argument as above with $a=H^3/P\in M^\times$ supplies an appropriate $Z$ and $h$.


[divisortest.py](divisortest.py) checks the eliminations directly over $\mathbf F_{13}$ and $\mathbf F_{19}$, using all three scalar classes for sampled abscissa triples. The 264 split, 267 linear-plus-quadratic and 297 irreducible cases all gave the correct answer by (30). Of the 828 cases, (29) agreed in 807 and missed precisely 21 irreducible examples with only trace-zero roots, as allowed by its stated open condition. The code checks the displayed discriminant identity as well.
