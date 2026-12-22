# A missing inner plane with zero excess

**Limitation and remedy.** The higher comparison for this specific field and coefficient fails at the second letter by [C14's obstruction](../C14/five-lift.md), §§2–4. This example proves a first-space assertion only. A [variation of the field](flexible.md) realizes a missing direction while passing the corresponding grade-four scalar test. More generally the [local matching argument](absorption.md) recovers the original configuration, with full local marked comparison, after a further extension of the sign-fixed field.

This calculation concerns two deep pairs with ramified additive $\alpha$ and external $g$. It yields a missing direction on $f$ without changing either the adjusted index difference or the input count. The local line action remains nontrivial. This is a first-space result and leaves the ordered higher comparisons as a separate problem.

## The field and spaces

Let $K=\mathbf Q_3(\lambda)$ with $\lambda^2=-3$, and $H_0/\mathbf Q_3$ unramified of odd degree $l$. Set
$$
   \pi^3=\lambda,\quad H=K(\pi)H_0,\quad D_0=\mathbf Q_3(\pi^2)H_0,
                  \qquad k=\mathbf F_{3^l}.
$$
Thus $\pi^6=-3$ and $\pi^2$ is a cube root of $-3$. Normalize $v(\pi)=1$, and let $\iota$ fix $D_0$ and negate $\pi$. Write $\mathcal U_j$ for unit cube classes of depth at least $j$ in $H$, and $P^\pm=(1\pm\iota)/2$. Write $\mathscr D(B)$ for the first Kummer evaluated by $[t]$ on $z^3=B t(t-1)$. Superscripts $\pm$ on filtration terms denote eigenspaces. The filtration has $k$ on grades $4,5,7,8$, the trace quotient $\mathbf F_3$ on grade nine and no other grades starting at four. Involution acts by the parity of the grade. This follows from the same cubing calculation as in [unit.md](unit.md).

Let $C=1+\pi^8$. Take $h$ to be the restriction to $H$ of a ramified anti-invariant character of $K$. Thus a representative for its cube class is
$$
                       h=1+\pi^7 b+O(\pi^9),\qquad b=1\text{ or }-1 .
$$
Indeed $\zeta=(-1+\lambda)/2$ divided by $(1-\pi)^3(1-\pi^2)^3$ agrees with $1-\pi^7$ modulo $\pi^9$. An unramified component changes only the last grade. We can choose the representative with $\iota h=h^{-1}$, by applying the anti-invariant projection on cube classes with a suitable representative.

The scalar and opposite spaces coincide, and the two inner spaces have the following exact description:
$$
\begin{aligned}
 \mathscr D(C)=\mathscr D(C^{-1})
        &=\{z\in\mathcal U_4:\operatorname{gr}_4 z=0\}
          =\mathcal U_5,\\
 \mathscr D(C h^{\pm1})
        &=\{z\in\mathcal U_4:
              (\operatorname{gr}_4z,\operatorname{gr}_5z)
                 =(\pm b x^3/2,-(x+x^3+x^9)/2)
                         \text{ for some }x\in k\}.
\end{aligned}                                                   \tag{1}
$$
Here $\operatorname{gr}_4,\operatorname{gr}_5$ read the indicated coefficients of any unit representative of depth at least four. There is no lower ambiguity since cubes in this subgroup first occur at depth six. In particular
$$
 \dim P^-\mathscr D(C)=2l+1,\qquad
 \dim P^-\mathscr D(C h^{\pm1})=2l+1-d,\qquad
    d=\begin{cases}2&3\mid l,\\1&3\nmid l.\end{cases}            \tag{2}
$$
The full grade-four projection of the latter spaces is $k$. The pure invariant subspace in each has dimension $l+d$, and the pure anti-invariant subspace is exactly $\mathcal U_7^-$.

## Proof by generators

All four spaces contain the full $\mathcal U_7$. In the equation with any of the indicated coefficients $B$, take $z=\pi^j w$ for $j=1,2,3$ and $w$ an unramified unit. Solve for $t=1+s$ with $s+s^2=z^3/B$. At $j=3$ this gives any class on grade nine. At $j=2$ one has $t=1+\pi^6 w^3\bmod\pi^{10}$, so dividing by $(1+\pi^2w)^3$ leaves digit $w$ at depth eight. At $j=1$,
$$
                t=1+\pi^3w^3-\pi^6 w^6\bmod\pi^8 .
$$
Divide by $(1+\pi w)^3(1-\pi^2 w^2)^3$. The remaining leading digit at depth seven is $w$. These evaluations span the three successive grades.

For the other generators use $V=2t-1$ and take
$$
            B=1+\pi^7 b'+\pi^8 a+O(\pi^9),\qquad
            z=-1-\pi^2 v ,
$$
with $(b',a)=(0,1),(0,-1),(b,1),(-b,1)$ and $v$ an unramified lift. Then
$$
              V^2=1+4z^3/B
                      =\pi^6(1-v^3)+\pi^7 b'+\pi^8(a+v)
                                                  \pmod{\pi^9}.
$$
This uses $4=1-\pi^6$. For every $s\in k^\times$ choose $v$ of residue $1-s^2$. The leading digit is $s^6$, so both square roots exist by Hensel's lemma. Take the root with leading digit $s^3$. Successive coefficients of $V$ at depths three, four and five are
$$
                 s^3,\qquad b'/(2s^3),\qquad
                  \frac{a+1-s^2-(b')^2/s^6}{2s^3}.
$$
Unramified lifts have no carries at these relative precisions. In $t=(1+V)/2$ the constant $1/2$ agrees with the cube $-1$ up to depth six. Remove the leading third digit using $(1+\pi[s])^3$, with brackets for an unramified lift. Thus the two displayed digits after the first are the actual cube-class grades four and five. With $x=s^{-1}$ they give
$$
                   \left(\frac{b' x^3}2,\
                         \frac{(a+1)x^3-x-(b')^2x^9}{2}\right).
$$
For $b'=0$ the second coordinate is bijective for both $a=1$ and $a=-1$, by nonsquareness of $-1$ for odd $l$. For $b'\ne0$ the first is bijective, and the second is as in (1). In each case these are $l$ independent dimensions on top of the $2l+1$ already found in $\mathcal U_7$. Each first Kummer space has dimension $3l+1$ by the local scalar index over $H$. This proves equality throughout (1), without needing to bound other evaluations separately.

Let $F$ be residue Frobenius. The map $1+F+F^2=(F-1)^2$ has kernel comprising the $x$ with $x^3-x\in\mathbf F_3$. The map $x\mapsto x^3-x$ has kernel $\mathbf F_3$ and image the trace kernel, which contains $\mathbf F_3$ precisely when $3\mid l$. This proves (2) and the remaining subspace statements.

## Descent on the two inner pairs

Use the hypotheses of $\texttt{scalarkummer:ramified}$ with the two gaps of depth at least six over $K$, the external $g$ and the two inner directions $e+f,e-f$ in the given coordinates. The gap class $h$ restricts as above. The common normalization has $[x\bar x]=0$, so $C$ is an available common coefficient over $D_0$. In additive notation on cube classes the argument at $\texttt{scalarkummer.tex:589–615}$ gives
$$
 L_H=(e+f)\mathscr D(C h)+(e-f)\mathscr D(C h^{-1})
                                            +g\mathscr D(C^{-1})
$$
up to interchanging the first two directions. In detail the internal disks have effective coefficients $C h^{\pm1}$ modulo cubes, with the other two factors fixed to relative depth at least eighteen in $H$. The outer disk sees the elliptic coefficient $C^{-1}$ by using $T=1/v$, and the coefficient class itself on $g$ is supplied by torsion since $g$ is external. The three inclusions have full dimension. This argument does not require the unramified-extension enumeration later in that lemma.

The sign descends the middle by invariants and the planes by anti-invariants. Thus the descended inner condition is, up to unit and choice of orientation,
$$
     \{e P^+u+fP^-u:\ u\in\mathscr D(C h)\}.
$$
Let $D=\mathcal U_5^-$ be the additive scalar space. The $g$-space is pure $gD$ and the $f$-projection is contained in $fD$ with codimension $d$. The pure $f$-space is $f\mathcal U_7^-$. In particular in the notation of [C14](../C14/result.md)
$$
         P=X=0,\qquad \dim Z=d\ \text{on } f,\qquad
         E_0=\mathscr D(C h)\cap H^+,\quad \dim E_0=l+d ,
$$
where $H^+$ in the intersection denotes the invariant cube classes. The middle projection is $\mathcal U_4^+$ of dimension $2l$. It is killed by both $\alpha$ and $\beta$, since these additive classes have depth at least seven and the middle has depth at least four. Equivalently use the Lagrangian property of $\mathscr D(C h)$ and the fact that both classes lie in its pure anti-invariant subspace, by $\texttt{alocal:beta}$ and (1). In fact both characters occur purely on both plane axes.

The descended inner dimension is $3l+1$, the outer dimension is $2l+1$, and the additive scalar dimension is $2l+1$. Subtract the two first-kernel dimensions to obtain
$$
        d_E=2l,\qquad d_B=5l,\qquad
                         \Delta=d_B-d_E-3l=0 .
$$
Thus each copy reduces the dimensional count $p-z$ by $d$ with no offsetting excess. Unlike the line-split places of [unit.md](unit.md), $\alpha$ remains nonzero here. Consequently it is necessary to provide compatible actual higher Kummers for the mark before using this count in either terminal construction.

## A depth test for the higher comparisons

The degree-three extension $L=H(\sqrt[3]h)$ kills the gap character. Normalize the valuation on $L$ by giving $\pi$ value three, so $v_L(3)=18$. Write $\mathcal U_{L,j}$ for its depth filtration. Then for $B=C,C^{-1}$ one has
$$
                \mathscr D_L(B)\subset\mathcal U_{L,13}.
$$
Moreover if a cube class of $H$ has nonzero first digit, or zero first and nonzero second digit after removal of its valuation and residue, its restriction cannot belong to this space when the valuation class is zero.

For the bound take an elliptic point $z^3=B t(t-1)$ and reduce to $t$ a unit by inversion and interchange of $t,1-t$. The latter changes the generated space by the class of the coefficient, already of depth at least 24. Branch values only supply this class. Set $V=2t-1$, $u=1+z$. Then
$$
      B V^2-(u+\pi^2)^3
       =(B-1)+3u^3-(12+3\pi^2)u^2+(12-3\pi^4)u.
$$
In particular $V^2-(u+\pi^2)^3$ has depth at least $n=\min(24,18+v_L(u))$. If $m=v_L(V)$ satisfies $2m<n$, the element $u+\pi^2$ is a square, by its even valuation and leading square. Choose a square root $b$ such that $V-b^3$ has depth at least $n-m$, by factoring $V^2-b^6$. For $v_L(u)<6$ necessarily $m=3v_L(u)/2$ and $n-m\ge16$. For $v_L(u)\ge6$ either $m\ge12$ or $n-m\ge13$ in the square-root calculation. If $m\ge12$ then $t$ agrees with $-1$ to depth twelve. In the remaining cases $t$ agrees with $((1+b)/2)^3$ to depth at least thirteen, using $v_L(3)=18$. The grade twelve is removable by cubing from depth four. This proves the bound. More generally over any extension with $v(3)=2e$, the simpler congruence $V^2\equiv(1+z)^3\bmod\text{depth }2e$ gives $\mathscr D(B)\subset\mathcal U_e$ whenever $v(B-1)\ge2e$.

To calculate restriction explicitly write $h=1+b\pi^7+O(\pi^9)$ with $b=\pm1$. Then $\xi=\sqrt[3]h-1$ has valuation $7/3$ in the original normalization by the cube equation. Thus $L/H$ is totally ramified and $\omega=\xi/\pi^2$ is a uniformizer of $L$. We have
$$
   \omega^3-\pi^2\omega-\pi^4\omega^2=b\pi+O(\pi^3),
      \qquad
   \pi=b^{-1}\omega^3-b^{-3}\omega^7+O(\omega^9).
$$
Accordingly $1+c\pi+d'\pi^2+O(\pi^3)$, using unramified digits with $c\ne0$ in the residue field, has depth seven over $L$ after removing grades three and six by a cube. The digit is $-c b^{-3}\ne0$ in $k$. If $c=0$ and $d'\ne0$, then $\pi^2=b^{-2}\omega^6-2b^{-4}\omega^{10}+O(\omega^{12})$. The original term of depth three contributes only a removable ninth digit through this precision. Thus the second case has depth ten. Neither grade seven nor grade ten is divisible by three, so the leading digits are genuine.

In particular for $l=1$ an **anti-invariant** class of $H$ whose restriction lies in $\mathscr D_L(C)$ belongs already to $\mathscr D_H(C)=\mathcal U_5$. Its valuation class is zero, its first digit is excluded by the test, and there are no remaining anti-invariant grades below five. This is useful for the third plane discrepancy. No analogous conclusion holds by this argument for invariant classes, which can still have fourth digit.

Finally $C$ itself descends in cube classes. Indeed $4=1-\pi^6$ and $(1-\pi^2)^3=1-\pi^6+\pi^8\bmod\pi^{10}$, so $C$ represents $1/4$ on restriction. This relation concerns the coefficient, and does not descend all its new local points.

## Checks

Run $\texttt{python3 -B check_five.py}$. It implements arithmetic modulo $27$ with $\pi^6=-3$ and the optional unramified cubic given by $a^3=a+1$. It solves the residue-one and critical generators by square roots, checks their point equations to depth ten, and compares all resulting vectors with (1). The full dimensions are $4,10$ at $l=1,3$ respectively. The two scalar projections have dimensions $3,7$, and the two inner projections $2,5$. The test uses the normalized representative of $\zeta$ indicated at the start.
