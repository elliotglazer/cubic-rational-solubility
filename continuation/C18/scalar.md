# The elliptic first space at three over all unramified degrees

C18 local continuation for the order-nine application. The formulas below replace the elliptic enumeration in `paper/scalarplane.tex:137–166`, recover the ramified table of `paper/alocal.tex:479–506`, and distinguish which conclusions survive after an unramified extension of degree three. The threefold calculation remains a separate input.

## Coordinates

Let $K=\mathbf Q_3(\lambda)$ with $\lambda^2=-3$, $H/K$ unramified of degree $d$, $k=\mathbf F_{3^d}$ and $\operatorname{tr}:k\to\mathbf F_3$. Write cube classes additively. For $C\in H^\times/H^{\times3}$ write $n\in\{0,1,-1\}$ for its valuation modulo three. After removing this power of $\lambda$ and the Teichmüller residue, use the expansion
$$
         1+\lambda[c]+\lambda^2\big([c_2]+[c]^2/2\big)
           +\lambda^3[c_3]\pmod{\lambda^4}
$$
where brackets here mean Teichmüller lifts. Record $C$ by $(n,c,c_2,h_C)$ with $h_C=\operatorname{tr}(c_3)$. Indeed every depth-four unit is a cube by logarithms on the depth-two units. At depth three the changes by cubes are precisely $z^3-z$ over $k$, the trace kernel. The first two log digits $c,c_2$ are additive, since carries between unramified lifts cost $\lambda^2$. The third trace uses the displayed choice of lifts and is generally not an additive coordinate. For unit classes under test use the notation $(0,a,b,h)$.

Write $\mathscr D(C)$ for the Kummer space of $z^3=C\,t(t-1)$ in the evaluation coordinate given by the class of $t$, as in `scalarcluster.tex:71–88`. It contains $C$ by the branch points and has dimension $d+1$. For the dimension, the split first kernel has order three. On a sufficiently small open subgroup the isogeny acts via its derivative of valuation one, so its local image has index $3^d$ there. Passing to the full compact group introduces the factor of three from the kernel. We use also the Lagrangian property under local duality, as in `scalarplane.tex:83–88`.

## Nonunit coefficients

For $n\ne0$ the whole space is the direct sum of the line of $C$ and the unit classes given by the following formulas, with the free parameter running over $k$.

* At $n=1$, take $a=0$, $b$ arbitrary, $h=-\operatorname{tr}(cb)$.
* At $n=-1$, take $a$ arbitrary, $b=-ca$ and
$$
               h=-\operatorname{tr}\big(a(c^2+c_2)+c a^2+a^3\big).
$$

In fact write $t=1+s$ near one and $r=z^3/C$. For nonzero residual parameters one can take $r$ equal to $\lambda^2[b]$ or $\lambda[a]$ divided by the normalized unit of $C$ in the two respective cases. Then $s+s^2=r$, so $s=r-r^2+2r^3$ to the required precision. Substitution gives the displayed digits, using $1/2=-1$ in the residue field. The parameter zero gives the zero class. The leading free digit provides $3^d$ distinct units, exhausting the dimension together with $C$. In particular
$$
      \mathscr D(C)\cap\mathscr D(-C)=\langle C\rangle
                    \qquad(n\ne0),
$$
because the two unit subspaces intersect trivially.

## Unit coefficients

All evaluations are units modulo cubes. For $v(t)>0$ or $v(t-1)>0$ the positive valuation is a multiple of three. For $v(t)<0$, the valuation of $t(t-1)$ is $2v(t)$, so again $3\mid v(t)$. In these cases the first two log digits of $t$ are among those of $0,\pm C$ in additive class notation. For instance when $v(t)<0$, $t-1$ agrees with $t$ modulo depth three. The unramified line of depth three belongs to $\mathscr D(C)$ by local duality, since its Hilbert character vanishes on the units. Alternatively this follows from the dimension counts in the calculations below.

**First digit nonzero.** If $c\ne0$, then $a,h$ vary freely and the only condition is
$$
                b=F_C(a):=\frac{a}{c}(c_2+1+c^2)
                           -(a/c)^{1/3}-a^3/c.                       \tag{1}
$$
To check this, let $t$ have residue $x\notin\{0,1,-1\}$, and put $B=x/(x-1)$. The correction to the second log digit from $([x]-1)/[x-1]$ is
$$
      r=\left(\frac{[x]-1}{[x-1]}-1\right)/\lambda^2\bmod\lambda,
      \qquad r^3=B(1-B).
$$
Indeed apply residue Frobenius to this definition and expand $[x]^3-1=([x]-1)^3+3[x]([x]-1)$. Thus the first two equations for $C\,t(t-1)$ to be a cube read
$$
            c+(1+B)a=0,\qquad
            c_2+(1+B)b+r+(B-B^2)a^2/2=0.
$$
Here the second log digit of $t-1$ is $r+B b+(B-B^2)a^2/2$, by direct multiplication of the lifts. Eliminating $B=-1-c/a$ gives $r=1-(c/a)^{2/3}$ and (1). Every $a$ except $0,\pm c$ occurs in these residues. For each such residue choose $z$ solving the residual equation and lift $t$ by the unit derivative $2t-1$. The three remaining $a$ occur on the zero and branch classes, and also satisfy (1). The residue $x=-1$ is impossible since $1+B=0$. This proves the formula by dimension.

For the opposite coefficient use log digits $-c,-c_2$. Writing $a=cw^3$ and comparing (1) gives
$$
             w^3-w=c^2(w^3-w)^3.
$$
The right hand side equals the left precisely for $w^3-w\in\{0,1/c,-1/c\}$. The image of $w\mapsto w^3-w$ is the trace kernel. Including the free third trace, one gets
$$
       \dim(\mathscr D(C)\cap\mathscr D(-C))
                  =2+\mathbf1_{\operatorname{tr}(1/c)=0}.            \tag{2}
$$

**First digit zero.** Put $s_0=1+c_2$. If $s_0$ is zero or nonsquare, the condition is just $a=0$. If $s_0=r_0^2\ne0$, the condition, with $h$ always free, is
$$
\begin{array}{c|c}
 a&\text{condition on }b\\ \hline
 0 &\operatorname{tr}(r_0 b)=0\\
 \pm r_0 &\operatorname{tr}(ab)=-h_C .
\end{array}                                                         \tag{3}
$$
Indeed a nonzero first digit requires $x=-1$ by the preceding first equation. Write $t=-(1+\lambda[a]+\lambda^2([b]+[a]^2/2)+\lambda^3 z)$ modulo depth four. The normalized product $C\,t(t-1)$ then has second digit $c_2+1-a^2$. If that vanishes, the third digit has trace
$$
              h_C+\operatorname{tr}(a+ab-a^3)
                   =h_C+\operatorname{tr}(ab).
$$
This is the full cube condition, so every class with $a=\pm r_0$ in (3) occurs. Differences within the $r_0$ row give the $a=0$ row. Counting yields the claimed dimension. When no nonzero root exists the space lies in $a=0$ and has its full dimension.

If $c=c_2=0$, the opposite-coefficient intersection has dimension $d+\mathbf1_{h_C=0}$. When $c=0$, $c_2\ne0$ it has dimension
$$
       d+1-\mathbf1_{1+c_2\in k^{\times2}}-\mathbf1_{1-c_2\in k^{\times2}} .
$$
Indeed any two nonzero square roots for the two different values span different $\mathbf F_3$ lines.

## Application to the pure order-nine row

Suppose $h_0$ is a ramified element of $\mathscr D_K(0)$, so its first two log digits are $t\in\mathbf F_3^\times,0$ by (3). If $h_0\in\mathscr D(C)\cap\mathscr D(-C)$, then $C$ is a unit. If $c=0$, (3) forces $c_2=h_C=0$, so $C=0$. If $c\ne0$, adding the equations $F_C(t)=F_{-C}(t)=0$ gives $c_2=0$. The remaining equation is $c=c^{-1/3}$, or $c^4=1$.

Over $K$ the latter possibilities are $c=\pm1$ with arbitrary third trace. Over $K(i)$ suppose, as in `alocal.tex:494–501`, that $C$ is fixed by an involution negating $\lambda$. A nonzero first digit then has to be $c=\pm i$ and the third trace is zero. These reproduce the coefficient classes of that table. Equation (2) proves $\mathscr D(C)=\mathscr D(-C)$ in the indicated fields. For any $d\ge3$ with $c\ne0$ the dimension in (2) is at most three, strictly smaller than $d+1$. This distinguishes the two quadratic cases from higher unramified extensions.

## A limit on the two-pair comparison

The inclusion $\mathscr D(C)\subset\mathscr D(C+h_0)+\mathscr D(C-h_0)$ in `scalarplane.tex:130–170` need not hold after an unramified cubic extension, even with $h_0$ coming from $\mathscr D_K(0)$ and lying in $\mathscr D(C)$. Take $C$ the class of $\lambda^{-1}$ and $h_0$ the unit class with digits $(a,b,h)=(1,0,-1)$ over $K$. These satisfy the required memberships over $K$ by (3) and the nonunit formula. After unramified extension of degree three, all the third traces of classes from $K$ vanish. Let $v$ be a unit class from $K$ with first two log digits $(0,1)$. Then $C+v$ lies in both $\mathscr D(C+h_0)$ and $\mathscr D(C-h_0)$. Indeed the unit corrections $v\mp h_0$ have first two digits $(\mp1,1)$, satisfying $b=-ca$ for $c=\pm1$, and every trace in the formula vanishes. But $v$ is outside $\mathscr D(C)$, where $b=0$ for all unit classes. Taking orthogonal complements with the Lagrangian property proves the failure of the inclusion over this extension. The two degrees actually used by the paper are unaffected.

## Checks

The script `python3 -B check_scalar.py` loads only the arithmetic definitions and elliptic enumerator of the original `checks/scalar-plane.py`. It separately computes the displayed digits and checks exact equality of every unit subset and the opposite-coefficient intersections. For $d=1$ all 81 classes matched, with 56 intersections of dimension one and 25 of dimension two. For $d=2$ all 729 matched, with respective counts 486, 182 and 61 in dimensions one through three. The general result and the counterexample above follow by calculation, independently of this comparison.
