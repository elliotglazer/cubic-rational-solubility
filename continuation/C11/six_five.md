# C11 · Excluding the trigonal quotient of second degree five

Provisional continuation of `six_four.md`, with the same hypotheses and notation. We exclude $m=5$ and obtain $6\le m\le7$ in the geometrically branched trigonal case of degree six.

## 1. The only new reduction at 11

Since $m$ is odd, $G$ is rational geometrically by `six_three.md`, §1. At 11 every horizontal component therefore has rational normalization, with labels and degrees as in `six_four.md`, §1. Equations and labels of degree $k\le3$ on a fixed component have already been tested, as have those with $k\le1$ in a conjugate pair. Thus if a fixed component has $k\in\{4,5\}$ the other components are constant in $t$. If a conjugate pair has $k=2$ its remaining component is fixed and constant in $t$. The degree-four and conjugate-pair tests of `six_four.md` therefore still apply, as does the final exclusion of a fully constant horizontal configuration. We only need a single Frobenius-fixed component of $t$-degree five.

Write $d\in\{1,2,3\}$ for its degree over $v$, with ordered labels $h_0$ for $d=1$, $h_1,h_2$ for $d=2$, and $h_0,h_1,h_2$ for $d=3$. Take $v=V/W$ as in `six_three.md`, §3, with the marked parameters $x_i$ and $V,W$ coprime homogeneous forms of degree $d$. Write $t=X/Y$ with coprime binary quintics. Put
$$
 S=W^2,\quad R_n=S+3V^2,\quad C=X^3S+(6R_n-9S)Y^3,
 \qquad P=X^3 C^2 S-4R_n^3Y^9 .
$$
Here $F=XP/(Y^{10}W^6)$ and $P$ is a binary form of degree $45+6d$. Because $X$ does not vanish at the marked points, it is prime to $R_n$. Therefore $X$ and $P$ are coprime, including at infinity. Their total odd-part degree is at most four. The odd-part degree $s$ of $X$ must be 1 or 3. Thus $X$ has shape
$$
                     X=U B^2,
$$
with $U$ a squarefree binary form of degree $s$ and $B$ of degree $(5-s)/2$, independently taken up to scalars. For $s=1,3$ there are 1,596 and 15,840 choices before excluding $X(x_i)=0$. This exclusion costs respectively 12 and 144 choices per marked conjugate pair. Then $Y(x_i)=X(x_i)/h_i$ gives $2d$ independent linear equations on $Y$ by ordinary interpolation. There are $11^{6-2d}$ choices, retaining possible common factors during the sieve.

## 2. A character test for the second factor

The odd-part degree of $P$ is at most $4-s$ with odd parity. Thus up to a scalar and a square over $\mathbf F_{11}$ it is a binary form of degree $4-s$. If necessary multiply the odd part by a power of a rational linear square to reach that degree. Such a square never vanishes at a nonrational parameter. Every scalar in $\mathbf F_{11}^*$ is square over $\mathbf F_{121}$. At the 55 nonrational parameter pairs in $\mathbf P^1(\mathbf F_{121})$ use a representative of each and require that some single projective form of degree $4-s$ have the same quadratic characters there as $P$, ignoring tests with $P=0$. All $12$ linear or $1,464$ cubic forms are included. A common rescaling of $V,W$ at each parameter has no effect on this test since $P$ has degree six in them.

The program `six_res5.cpp` intersects masks of eligible forms at all such parameters, then checks coprimality of $X,Y$ including at infinity. Counts are

| $d$ | $s$ | tested | character survivors | coprime survivors |
|---:|---:|---:|---:|---:|
| 1 | 1 | 23,191,344 | 1,584 | 0 |
| 1 | 3 | 229,805,136 | 120 | 0 |
| 2 | 1 | 20,542,896 | 0 | 0 |
| 2 | 3 | 203,233,536 | 0 | 0 |
| 3 | 1 | 17,858,880 | 0 | 0 |
| 3 | 3 | 176,390,784 | 0 | 0 |

These numbers use $1,9\cdot12,9\cdot106\cdot12$ choices respectively of the marked parameters and $v$ together. The agreement condition is used only as a necessary test. Run `python3 -Bu verify_six_five.py` to check the new cases, in addition to the earlier tests in `verify_six_four.py`.
