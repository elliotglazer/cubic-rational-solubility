# Higher digits in the reciprocal scalar test at the nonrational residues

Work under [local rigidity](../C09/local-rigidity.md). Write $L$ for a finite extension of $\mathbf Q_3$ containing $\zeta$ and with degree prime to three. Let $e$ be its absolute ramification index, $w(3)=1$, $N=e/2$, and let $F$ be its residue field of cardinality $Q$. The leading scalar digit under consideration is $i$ with $i^2=-1$ in $F$. Either square root may be used. Thus $F$ contains $\mathbf F_9$. The first nonzero class of $D$ is a rational unit in the line of $4$. We may take $D_0=4$ by simultaneous negation of the two prescribed upper readings on the reciprocal elliptics if necessary.

The test classified below is **matching the two scalar second digits**, as a necessary condition for a genuine mark. The higher comparison on the original fivefold is a separate condition. By the ordered divisions in the local-rigidity note the scalar test is equivalent to finding two trace-zero elements $q,q'$ of $M=L(\delta)$, $\delta^3=4$, with
$$
            N_{M/L}q=T,\qquad N_{M/L}q'=1/T,\qquad
                               qq'\in L^\times M^{\times3}.           \tag{1}
$$
For the reverse implication, the third condition makes the product of the ordered ratios trivial on $M$, so the lowers differ over $L$ by at most a multiple of $d$, after reversing the second deck. This is absorbed by the first reading of $D$ on either curve. The ordered elements are realized by actual points. For $q=x\delta+y\delta^2$, the point on $E(T)$ has coordinates $(-4xy,-4x^3)$, with first class $4$, and the three ordered roots of the division cubic are the conjugates of $q$. The same formula applies to $q'$. In this note all $x,y$ in that description are nonzero by the nonrational residue condition below.

## 1. A finite criterion

Choose a uniformizer $\pi$ with $\pi^e=3\chi$ where $\chi$ is a Teichmüller unit. This follows by taking an $e$th root of a principal unit, since $3\nmid e$. Use the same symbols for Teichmüller units and their residues. Put
$$
       R=F[\pi]/(\pi^{N+1}),\qquad
       h=\ell/\pi^N\bmod\pi,\qquad h^2=-1/\chi .
$$
This ring identifies with the coefficient ring modulo terms of order $>1/2$. Write $A\in\{1,2\}$ for $e\bmod3$, and $B=3-A$. The letters $A,B$ here denote only these two grade residues.

Scalar classes normalized to leading digit $i$ have representatives $T=1+3(i+z)$ with $z\in\pi R$. Two representatives are equivalent precisely modulo the additive shifts
$$
                       z\longmapsto z+c+c^3/3,\qquad w(c)>1/3.        \tag{2}
$$
In (2) perform the division before reducing to $R$. Indeed a cube congruent to one to depth $>1$ has cube root $1+c$ as indicated. Expand its cube, dropping $c^2$ from the coefficient after division by three. Units of depth $>3/2$ are cubes. In coefficient computations in (2), a term $u\pi^j$ contributes $u\pi^j+\chi u^3\pi^{3j-e}$, since all mixed terms are beyond the precision used.

The **canonical data** of $z$ are obtained in increasing order of exponents. Erase all coefficients at grades $j<N$ congruent to $B\bmod 3$ by (2), retaining the induced changes at grade $(e+j)/3$. At grade $N$ keep only $\operatorname{Tr}_{F/\mathbf F_3}(z_N/h)$. Indeed $N\equiv B\bmod3$ and the shifts at $N$ have image $h\{u-u^3:u\in F\}$. Thus the other data are the coefficients at grades congruent to $A$ or zero modulo three.

Choose two auxiliary polynomials
$$
          p=\sum_{0<j\le N,\ j\equiv A}p_j\pi^j,\qquad
          q_*=\sum_{0<j\le N,\ j\equiv B}q_j\pi^j,\qquad p_j,q_j\in F .
$$
Define
$$
        R_*=\big(3(q_*+p^2+p q_*^2)\big)^{1/3}.                       \tag{3}
$$
The meaning is formal. Retain terms of $q_*+p^2+p q_*^2$ through grade $N$, multiply each by $\chi^{-1}\pi^e$ and take cube roots coefficientwise, dividing the exponent by three. All orders inside the parenthesis before multiplying by three are congruent to $B\bmod3$, so this operation is well defined. All output grades exceed $e/3$.

**Criterion.** Solve uniquely for $y\equiv i\bmod\pi$ in $R$ by
$$
            (1+p+q_*)y^2+(p-q_*)y+1+R_*=0 .                         \tag{4}
$$
Then (1) holds exactly when some choice of these two auxiliary polynomials gives the prescribed canonical data of
$$
                       z=1+y^3+y^2-y-i.                             \tag{5}
$$
This is a finite test using only the residue field and $N$ coefficients, including exceptional cases with many initial vanishing coefficients. Section 3 below gives triangular elimination and counts on the first nonzero stratum.

## 2. Proof of the criterion

Set $W=\delta-1$, so $W^3=3(1-W-W^2)$. As in local rigidity, normalize the two ordered elements individually by base scalars to take the form $\delta(1+yW)$ and $\delta(1+y'W)$. Write their product, up to a base scalar, as
$$
       \eta^j(1+bW+cW^2)^3,\qquad
       \eta=W^3/3,\quad j=0,1,2,\quad w(b)>-1/3,\quad w(c)>-2/3.
$$
All coefficients of the cube in $1,W,W^2$ are integral with reduction $1,0,0$. Since $\delta^{-2}=(1+W)/4$, comparing coefficients gives the following residual polynomial for $(1+yW)(1+y'W)$, according as $j=0,1,2$:
$$
                         1+W,\qquad 1+W^2,\qquad 1-W .
$$
The nonrational digit requires $j=1$ and $\bar y,\bar y'$ the two square roots of $-1$. Conversely any normalized product obtained from $j=1$ and admissible $b,c$ has a factorization of the required form over $L$. Indeed after multiplying by $\delta^{-2}$ and dividing by the constant term, the quadratic factors by Hensel at its two distinct residual roots. The first root $\bar y=i$ is selected by the leading digit of $T$.

To the precision $w\le1/2$ put $p=3b^3,\ q_*=9c^3$. These yield exactly the two indicated arbitrary polynomials in $R$. For instance a term $b_j\pi^j$ gives $\chi^{-1}b_j^3\pi^{e+3j}$ for the first polynomial, and mixed terms in the cube have valuation $>1$ after multiplication by three. The same argument applies to $9c^3$. Expanding and reducing $W^3$ gives
$$
\begin{split}
 (1+bW+cW^2)^3 &=
  1+p(1-W-W^2)+q_*(1-W-W^2)^2+R_*W^2 ,\\
                     R_*&=3c+3b^2+9bc^2 .
\end{split}
$$
Here and in the next display equality is coefficientwise in $R[W]/(W^3)$. In detail $3b$ has depth $>2/3$, and the mixed terms with $W^3,W^4$ reduce to coefficients of depth $>1/2$. The term with $W^5$ contributes $9bc^2 W^2$. The three summands of $R_*$ have order $>1/3$, and their cubes sum to $3(q_*+p^2+p q_*^2)$ at the required precision, proving the formal prescription (3). Equivalently one may expand each of the three summands directly in the Teichmüller coefficients before reduction.

Multiplication by $4\delta^{-2}\eta=(1+W)(1-W-W^2)$ gives
$$
                 1+p+q_*+(-p+q_*)W+(1+R_*)W^2 .
$$
The quadratic with roots $y,y'$ is therefore precisely (4). Finally
$$
           N_{M/L}\big(\delta(1+yW)\big)
                   =4\big(1+3(y^3+y^2-y)\big).
$$
This gives (5) through the indicated precision. Conversely lift the two polynomials by choices of $b,c$, factor the exact product by Hensel as above, and use the exact norms. Their product is a cube since the product of the ordered elements is a base scalar times a cube. Adjust the two base scalars to make the individual norms exactly $T$ and $1/T$. This proves the criterion.


## 3. Elimination and counts

The criterion requires at most $Q^{\lfloor N/3\rfloor}$ choices. Indeed one may choose just the $q_j$ for $j<N$, solve the $p_j$ successively, check the remaining equations, and vary $q_N$ last to match the trace. Often the required number is bounded independently of the ramification. The following statements refer to a single choice of $i$.

* If $e=2$, all three angular classes pass the scalar test.
* If $e=6m+4$, every target with nonzero first canonical coefficient $z_1$ passes. There are $3(Q-1)Q^{2m}$ such classes. For $e=4$ all $3Q$ classes pass.
* If $e=8$, for a prescribed $z_2$ the grade-three datum must lie in the image of
$$
                  q\longmapsto i q^3-z_2q+i(q/\chi)^{1/3}.           \tag{6}
$$
This is sufficient, with the trace still arbitrary.
* If $e=6m+2$ and $m\ge2$, every target for which $z_2/i$ is a nonsquare passes. There are $3(Q-1)Q^{2m-1}/2$ such classes. For any $z_2\ne0$ the test requires at most three branches and two explicit linear equations over $\mathbf F_3$, each having image of codimension at most one. The vanishing case is still covered by the finite criterion.

Here and below $z_j$ denotes the **canonical** target at grade $j$. The last trace is always free. In fact changing $q_N$ by $a$ alters the top coefficient in (5) by
$$
                          -a+(i-1)(a/\chi)^{1/3}.
$$
Writing $(a/\chi)^{1/3}=hu$, its trace after division by $h$ changes by $\operatorname{Tr}_{F/\mathbf F_3}(iu)$, which is onto.

For the lower coefficients first note that changing $p_j$ at an allowed grade $j$ has no effect below $j$ and changes the coefficient there by $i$ times the change. The $p^2,p q_*^2$ in (3) give effects only in higher degrees. Thus these variables are obtained uniquely once the earlier coefficients are fixed. A coefficient $q_j$ at an allowed $j<N$ has a leading effect $-q_j$ which is removed by (2). Its contribution through this erasure at grade $(e+j)/3$ is $(q_j/\chi)^{1/3}$. The other direct effect through $R_*$ at that grade is $(i-1)(q_j/\chi)^{1/3}$, so together they give $i(q_j/\chi)^{1/3}$.

Here are the low-order expansion details. Implicit differentiation in the truncated rings, or substitution in (4) and (5), gives the linear part
$$
                        ip-q_*+(i-1)R_*.
$$
With $R_*=0$ the mixed quadratic coefficient of $p q_*$ and the coefficients of both $q_*^2,q_*^3$ are all $-i$. For example the first-order change of $y$ is $(1+i)p+(i-1)q_*-iR_*$. When $R_*=0$ the coefficients of $p q_*,q_*^2,q_*^3$ in $y$ are $i,1+i,i-1$, respectively. Substitution in $1+y^3+y^2-y-i$ gives the stated coefficients. The small check [digits-check.py](digits-check.py) verifies these jets separately on all 729 triples over $\mathbf F_9$.

For $e=6m+4$ a new $q_j$ with $j<N$ first contributes to an unerased condition at $j+1$. Its multiplier there is $-ip_1=-z_1$. There is no earlier contribution through (3) or the cube erasure since $e-2j\ge6$. Thus every grade divisible by three is solved uniquely if $z_1\ne0$. The $A$ grades and the final trace were accounted for already. This proves the assertions in this case.

For $e=6m+2$ with $m\ge1$, write $q_1$ for the first free coefficient. Grade two gives $z_2=i(p_2-q_1^2)$. Substituting for $p_2$ in grade three gives
$$
               z_3=i q_1^3-z_2q_1+
                     \begin{cases}
                         i(q_1/\chi)^{1/3},&m=1,\\
                         0,&m>1.
                     \end{cases}
$$
This proves (6). Now take $1<j<N$, $j\equiv1\bmod3$. Changing $q_j$ by $a$ leaves the previous conditions unchanged, and one must change $p_{j+1}$ by $2q_1 a$ to preserve grade $j+1$. At grade $j+2$ the mixed term contributes
$$
                  -i(p_2+2q_1^2)a=-z_2 a .
$$
The pure cubic has no further contribution since cubing has zero derivative and $3j>j+2$. The effect of the erasure and $R_*$ at grade $(e+j)/3$ appears this early only for $j=N-3$, when it contributes $i(a/\chi)^{1/3}$. All other effects of (3) occur later. Thus after grade three the remaining equations are ordinary linear equations with multiplier $-z_2$ until the last condition, where the map is
$$
                    a\longmapsto -z_2a+i(a/\chi)^{1/3}.             \tag{7}
$$
For $m\ge2$ and $z_2\ne0$, both the grade-three map and (7) are bijective if $z_2/i$ is a nonsquare, and have three-element kernels otherwise. For (7) this uses that $\chi=-1/h^2$ is a square. This proves the branch bound. When $e=2$ only the already established final trace calculation is needed.

For example over residue field $\mathbf F_9$ and $e=8$ there are $243$ possible classes per sign before the scalar test. The image count is $171$ for $\chi=1,i,-i$ and $219$ for $\chi=-1$. These numbers follow by evaluating the nine maps (6) on nine elements and summing three times their image sizes, as in the small check. In particular the higher coefficients can impose restrictions even when the nonrational leading coefficient is admissible.
