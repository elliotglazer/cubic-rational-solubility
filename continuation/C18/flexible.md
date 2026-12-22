# Varying the cubic local field in the inner calculation

The first example of [five.md](five.md) fails the second scalar comparison by [C14](../C14/five-lift.md), §§2–4. Here the leading digit of the gap can be prescribed independently of the two scalar spaces. This gives two examples of zero excess with a net decrease by one of $p-z$ which pass that particular scalar test. They also pass a simultaneous test for shifting the final two plane comparisons. The actual higher Kummers and their compatibility remain separate requirements.

## A variable digit

Write $k=\mathbf F_{3^l}$ with $l$ odd, and $H_0$ for the unramified extension of $\mathbf Q_3$ of degree $l$. Choose $a,b\in k^\times$ and put $d=-1-b$. Use any unramified lifts in brackets. Take
$$
  \pi^6-6[d]\pi^4+3=0,\qquad H=H_0(\pi),\qquad D_0=H_0(\pi^2),
       \qquad C=1+[a]\pi^8 .
$$
The polynomial is Eisenstein. We take
$$
   \lambda=\pi^3(1-2[d]\pi^4)^{-1/2}
               =\pi^3+[d]\pi^7+O(\pi^{11}),
       \qquad \zeta=(-1+\lambda)/2 .
$$
Then $\lambda^2=-3$, and the involution $\iota$ of $H/D_0$ negates $\pi,\lambda$. The unit filtration and projections are as in [five.md](five.md), with $v(\pi)=1$. Since $3=-\pi^6\bmod\pi^{10}$ we have
$$
    \frac{\zeta}{(1-\pi)^3(1-\pi^2)^3}
          =1+[b]\pi^7+O(\pi^9).
$$
The inverse changes the sign of $b$. An additional unramified character changes only grade nine. Thus the two anti-invariant gap representatives $h^{\pm1}$ have leading digits $\pm b$ at grade seven, with zero digit at eight. One can arrange $\iota h=h^{-1}$ by the anti-invariant projection. Also the class of $3$ has grade-four digit $2d$, so a comparison involving that class cannot in general be dropped.

## First Kummer spaces

Write $\mathscr D(B)$ for the full scalar Kummer in cube classes over $H$, evaluated by $[t]$ in $z^3=B t(t-1)$. Let $\mathcal U_j$ be the image of units of depth at least $j$ modulo cubes. Take $B=1+[b']\pi^7+[a']\pi^8+O(\pi^9)$, requiring $B$ invariant if $b'=0$. Then $\mathscr D(B)$ contains $\mathcal U_7$, is contained in $\mathcal U_4$ and has the following image in $\mathcal U_4/\mathcal U_7=k^2$ at the successive genuine grades four and five.

* If $b'\ne0$, the image is the graph parametrized by
$$
   \left(b'x^3/2,\ ((1+a')x^3-x-(b')^2x^9)/2\right),\quad x\in k.
$$
* If $b'=0$ and $1+a'=r^2$ is a nonzero square, the image is
$$
          \mathbf F_3r\ \oplus R_r,\qquad R_r=\ker\operatorname{Tr}_{k/\mathbf F_3}(r\,\cdot).
$$
* In every other case the image is $0\oplus k$.

Indeed the residue-one evaluations in [five.md](five.md) again generate $\mathcal U_7$, as $3$ agrees with $-\pi^6$ to the required precision. Setting $z=-1-\pi^2v$ for an unramified $v$ gives
$$
      (2t-1)^2=\pi^6(1-v^3)+[b']\pi^7+([a']+v)\pi^8\bmod \pi^9.
$$
Taking $v$ of residue $1-x^{-2}$ for each $x\in k^\times$ gives the displayed graph coordinates by the same extraction of square root and removal of grade three. For $b'\ne0$ they span $l$ dimensions. For $b'=0$ the second coordinate has rank $l$ except in the nonzero square case, where its image is $R_r$ since $r(r^2x^3-x)=(rx)^3-rx$. In that case take also $v=1$. The square root has leading digit $r$ at grade four and any grade-five digit arising from higher terms of $B$ can be ignored when $B=C,C^{-1}$, since the root then lies in $D_0$. More generally if $b'=0$ and $B$ has nonzero ninth digit, one must allow a translate of $R_r$ on the grade-four generator. The direct sum formula in the square case is for the invariant coefficients used here. All claimed dimensions now follow from $\dim\mathcal U_7=2l+1$ and $\dim\mathscr D(B)=3l+1$ by the scalar index.

## Finite choices

Choose $r\ne0$ with $r^2=1+a$. If $1-a$ is a nonzero square take $s$ with $s^2=1-a$ and $j=1$. Otherwise set $s=0$ and $j=0$, using $R_0=k$. Set
$$
 L(x)=(1+a)x^3-x-b^2x^9,\qquad W_f=L(k).
$$
The following three choices satisfy
$$
 b\in\langle r,s\rangle_{\mathbf F_3},\qquad
 \dim\ker L=2,\qquad W_f+(R_r\cap R_s)=k. \tag{1}
$$
The first condition puts the grade-four digit required by the second scalar comparison in the sum of the two invariant scalar images.

Encode $\sum c_i t^i$ as $\sum c_i3^i$ with $0\le c_i<3$. In degree five take $t^5=t+1$ and in degree seven take $t^7=t^2+2$.

| $l$ | $a$ | $b$ | $d$ | $r$ | $s$ | relation |
|---:|---:|---:|---:|---:|---:|---|
| 5 | 176 | 110 | 216 | 77 | 150 | $b=r+s$ |
| 5 | 95 | 200 | 153 | 200 | 234 | $b=r$ |
| 7 | 780 | 216 | 110 | 216 | 0 | $b=r$, $1-a$ nonsquare |

Here are short finite certificates. Each polynomial divides $T^{3^l}-T$ and has no linear factor, proving irreducibility as $l$ is prime. The kernels of $L$ have the following codes in order of the rows.
$$
\begin{array}{rrrrrrrrr}
 0&47&64&102&122&139&177&197&241\\
 0&15&21&114&120&126&219&225&240\\
 0&141&192&1242&1302&1434&1755&1815&1866
\end{array}
$$
The pairs $(\operatorname{Tr}(rL(x)),\operatorname{Tr}(sL(x)))$ at $x=1,t$ are respectively $(2,2),(2,1)$ in the first row, $(0,1),(1,1)$ in the second and $(0,0),(2,0)$ in the third. This proves (1). Run $\texttt{python3 -B check_flexible.py}$ to check all calculations in the residue fields directly.

These conclusions survive every odd unramified extension, including the cubic one killing an unramified $\beta$. Indeed the square statuses are preserved, and the nine roots exhaust the possible roots of $L$. For the trace calculation take an element $x$ of prescribed relative trace $1$ or $t$ to the old field. Relative trace commutes with $L$, since the coefficients lie in the old field and cubing is additive.

## Descent and a simultaneous shift

Use two deep pairs with external $g$ as in [five.md](five.md). In particular the two labels on the inner disks have gap classes $\pm h$ and the outer coefficient is $C^{-1}$. The descended threefold is the sum of
$$
 \{eP^+u+fP^-u:u\in\mathscr D(C h)\},\qquad
 gD_g,\qquad D_g=\mathscr D(C^{-1})^-.
$$
Write $D=\mathscr D(C)^-$, $\Pi_f=P^-\mathscr D(C h)$. All three spaces $\Pi_f,D,D_g$ contain $\mathcal U_7^-$ and are contained in $\mathcal U_5^-$. Their images modulo $\mathcal U_7^-$ are $W_f,R_r,R_s$, respectively. The pure first $f$ direction is exactly $\mathcal U_7^-$ since the grade-four graph coordinate is bijective. Thus $\alpha$ and an unramified $\beta$ occur purely on both plane axes. The middle projection $\mathcal U_4^+$ kills both characters by the depth bound for the Hilbert pairing. The scalar torsion digit $\tau$ has depth eight and kills the plane projection. With $y=0$ the two evaluation rows on the new projected inputs are therefore zero.

By (1) we have both $D+D_g=\mathcal U_5^-$ and
$$
           \Pi_f+(D\cap D_g)=\mathcal U_5^- . \tag{2}
$$
The first equality uses also the independence of $r,s$ when $s\ne0$, which follows from $a\ne0$. In particular an additive discrepancy on the $f$ axis of depth at least five can be moved to the actual projected plane by a last letter $Z$ in both scalar spaces. If a pure $gZ$ is required it is available. The middle correction determined by that new projection is still necessary. The equality does not control lower grade-one discrepancies.

Write $p$ for the dimension of the projected inputs modulo the scalar plane, $X$ for the dimension of the pure inputs there, and $z$ for the codimension of the projected plane inside the scalar plane, taking intersection there. Using (1), on the two axes these numbers are
$$
 \begin{array}{c|rrr}
     &p&X&z\\ \hline
   f&1&0&2\\
   g&1&1&j
 \end{array}
$$
Indeed $W_f$ has codimension two and projects onto $k/R_r$, so its intersection with $R_r$ has codimension two in $R_r$. The dimension of the pure middle is $l+2$. Since $\dim D=2l$, $\dim D_g=2l+1-j$ and the inner threefold condition has dimension $3l+1$, we obtain
$$
 d_E=2l-1,\qquad d_B=5l-j,\qquad
                    \Delta=d_B-d_E-3l=1-j.
$$
Thus the first two rows have $\Delta=0,\ p-z=-1$. The last has $\Delta=1,\ p-z=0$ and combines numerically with [unit.md](unit.md) giving the same totals.

For the section map in C14's graph, the two new inputs use the same one-dimensional subspace $\mathcal U_5^-/D$ of the additive quotient. A lift of its generator can be chosen freely within its coset modulo $D$. For $j=1$ choose that lift outside both $\Pi_f$ and $D_g$. Each forbidden subset is proper in the coset, so their union cannot exhaust it over $\mathbf F_3$. The pure projected input on $g$ now maps nontrivially to its one-dimensional target, and the $f$ input covers one of its two missing directions. A separate independent old $f$ input can cover the other by prescribing the donor $D$ component. This last prescription presupposes the required old input exists and is available independently of the other constraints. It is a local contribution to the graph, with no assertion that the entire global graph exists.
