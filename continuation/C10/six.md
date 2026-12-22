# C10. A rotated six-factor construction and its limitation

Use the hypotheses and the marked first-kernel coordinates of notes/h3-mixed-terminal.md §§1,4. Work over a number field containing $D,\zeta$, so that all the signs split and the two inputs of a binary cubic may be varied independently. Use $\lambda=\zeta-\zeta^2,\ \alpha=[q],\ \psi=[P]$, with brackets denoting additive cube classes. Assume $\alpha,\psi$ independent. Put
$$
 X=(\lambda+D)/(\lambda-D),\quad
 u=\lambda(1+X),\quad \bar u=-\lambda(1+1/X),\quad
 r=u^3,\quad \bar r=\bar u^3,\quad h=r-\bar r .
$$
Thus $[h]=-\alpha$ by $1+X^3=(1+X)^3/q$.

## Three genuine witnesses on a common scalar

For any $d,x\ne0$, put
$$
 U=x^3-d,\qquad V=rx^3-\bar r d,\qquad F=UV,\qquad z=V/U,
 \qquad C=\frac{z}{(z-r)(z-\bar r)} .
$$
Work on the open where the expressions are defined. Since $z-r=hd/U,\ z-\bar r=h x^3/U$,
$$
 m=[C]=[F]-[d]-\alpha,\qquad
 m_1=m+\alpha=[F]-[d],\qquad t=m-\alpha .
$$
On the normalized mixed surface the genus-two point $(1,z)$ gives first Kummer readings
$$
                  H=[V/U],\qquad [d]
$$
in the two respective coordinates, up to the respective torsion readings $m,m_1$ and the choice of generators. This follows directly from the two evaluation functions in the mixed note.

On $E_b:y(y+b)=s^3$ the following are points:
$$
\begin{array}{c|cc|cc}
 b&s&y&[b]&[y]\\ \hline
 -hdF&uF&FV&m-[d]&-H\\
 -hF&\bar u F/x^2&FV/x^3&m+[d]&-H .
\end{array}
$$
Indeed $V-hd=rU$ and $V-hx^3=\bar r U$. The function $y$ has divisor three times the difference of the branch point $(0,0)$ and infinity, so gives the first-isogeny reading, with torsion line $\langle[b]\rangle$. In particular **taking $d=P$ gives actual points on the required pair of pure axes**, simultaneously with a mixed point whose second coordinate is the desired $\psi$. This uses a single scalar throughout.

For generic $x$, $H$ and $t$ are independent modulo the fixed classes. At a simple zero of each of the two distinct cubics their valuation ratios are opposite. The same applies to a numerical specialization with two fresh primes, one on each cubic with valuation nonzero modulo three. The three points are then nontorsion. Indeed after scalar ramification at a fresh prime the only three-power torsion is the first kernel, as in the scalar inertia calculation of paper/basejoint.tex.

## What is needed to match the projections

Suppose $d=P$ and $t,\alpha,\psi$ remain independent. For both marked pure upper readings $\beta_\pm=\psi\pm\alpha$ to belong to the spans obtained from these points and the two torsion lines, it is necessary and sufficient that
$$
                    H=\pm t.
$$
In fact write $\beta_\pm=c_\pm H+a_\pm(m\pm\psi)$. Both $c_\pm$ are nonzero by independence. If they are equal, subtraction gives $-\alpha$ in the span of the two torsion lines, impossible. If opposite, addition shows $a_+=1,a_-=-1$, and thus $c_+ H=-t$, proving the claim and the converse. The two alternatives are equivalent respectively to
$$
             [U]=\alpha-\psi\qquad\text{or}\qquad [V]=\alpha-\psi,
$$
by expanding $H-t$ and $H+t$. Each asks for a point on the fixed diagonal cubic
$$
               x_0^3-P y_0^3=(q/P) z_0^3.                       \tag{1}
$$
This is exactly the first Kummer condition $\psi$ on $E_q$. Indeed $q=P x_0^3-P^2 y_0^3$ after scaling. Evaluating $y=P^2 y_0^3$ or translating and changing generator gives the desired line, and the converse follows from the cube product in the elliptic equation.

There is a second condition. The map $\lambda^3\operatorname{pr}_W$ from the original lattice into the normalized one reduces on the gluing generators to $0,e_2$ and vanishes on the other generators. The upper evaluation at $w_1$ has the same kernel. Hence a global marked point would require the **separate** mixed Kummer reading $(0,\psi)$, as in C26/rm.md. From the above mixed point and torsion alone this would require $H\in\langle m\rangle$, inconsistent with $H=\pm t$. Even solving (1) therefore does not suffice for the method using just these witnesses. This argument does not exclude further independent Kummer classes on the same twist or a different construction.

## Rational model of the fixed auxiliary cubic

For $D^2=n=1-4s,\ s=1/q$ and $P=(1-D)/(1+D)$, equation (1) descends to a rational cubic
$$
                  X_0^3+3n X_0^2 Y_0+3n X_0 Y_0^2+n^2Y_0^3=s Z_0^3.
$$
To see this replace (1) by $P a^3+P^{-1} b^3=q c^3$, taking $a=x_0,\ b=-P y_0$. Substitute $a=(1+D)(X_0+D Y_0),\ b=(1-D)(X_0-D Y_0),\ c=2s Z_0$, and cancel the common scalar. The changes are invertible over the ordering field. For a degree-prime-to-three extension, a point on this smooth plane cubic yields a rational point by taking the trace divisor and a combination with the hyperplane divisor of degree one, then using Riemann–Roch. Thus passing to such an extension cannot by itself avoid (1).

At $t=0$ the independence hypothesis fails. All three pure projections are then automatic. The two marked $\beta_\pm$ are the torsion lines of their axes, while the first pure axis has coefficient $1/q$ and a $\psi$-point by
$$
 \frac{1}{qP}=\frac1{(1+P)^2}=\frac{1^3-P(-1)^3}{(1+P)^3}.
$$
These are assertions only on the pure projections. For $v_3(a)>0$ in the parameter of result.md, the scalar $t=0$ is locally excluded by wild.md or C26/rm.md.
