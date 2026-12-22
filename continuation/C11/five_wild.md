# C11 · The last degree-nine orbit on a coordinate line

Provisional, 22 December 2026. Assume $\deg u=5$ and the hypotheses of `five.md`. Combining with the preceding degree and linear-system checks, the following argument would **exclude the geometrically connected unramified character in degree five**. It involves no assumption on the rank of the elliptic target. It leaves the geometrically branched case open.

## 1. Local setting and the orbit

Use the notation $r_1,r_2,r_3,1$ on a lifted split chart and $g=1/(3u)$ on the target. Then
$$
             r_1r_2r_3=g^2,\qquad 1+\sum r_i=1-t .
$$
By `five_small.md`, `hyperplane.md` and `additive_hyperplane.md`, in either the split or additive case there is one orbit under wild inertia $I$ of nonconstant projective reductions outside the opposite-pair lines, counted on the target in the split charts. Its total degree is nine. In the additive case the distinguished inner projection is separate, and the split charts here are confined to $v(y)\le3/2$. Every vertex under consideration is a disc without a tame centre by the tame lemma `notes/fano-signed-skeleton.md`, §2. Thus it lies in a side disc in the Tate parameter, or in an additive split chart in $h=y/x$ as in `additive_hyperplane.md`, §3. All its finite open directions lie in the same chart. In the additive case a disc of centre valuation $1/2$ without a tame centre is strictly smaller than the $1/2$ Gauss disc. It lies in a nonzero finite direction there, where one of the two analytic lifts applies on the entire direction.

The projective reductions in this orbit are on a coordinate line. Indeed if all four coordinates survive, $v(g)=0$ and $v(t-1)=1/3$ by the Fermat identity since the reduction is outside the opposite-pair lines. The argument of `frobenius.md` gives cost at least nine in $\deg g$ for nonconstant $\bar g$, impossible. If $\bar g$ is constant, `wild.md`, §1 makes the reduced scaled $t-1$ constant as well. The elementary symmetric functions then make all three roots constant. At most one coordinate can vanish since two would give an opposite pair.

On a coordinate line write the three surviving projective coordinates up to permutation as
$$
                            (1:R:-1-R).
$$
For later counts the following three possibilities are exhaustive. All functions are on the rational geometric residue line of the vertex, and $m$ denotes the order of a zero of $A$, of $1+A$, or of a pole of $A$.
$$
\begin{array}{c|c|c|c}
\text{orbit size}&\text{residual translations}&R& \text{finite preimages of each value }0,-1,\infty\text{ of }A\\ \hline
 3&\text{for the stabilizer}& A^3,\ \deg A=1 & m=1\\
 1&\text{nontrivial}& A^3,\ \deg A=3 & m=1\text{ in groups of three}\\
 1&\text{trivial}& A^3,\ A=A_0^3,\ \deg A_0=1 & m=3
\end{array}                                                    \tag{1}
$$
The preimage in the infinite direction, when present, is omitted from the last column. The three discs in the first case are disjoint since they have equal radius and distinct centres modulo that radius. They are counted in one period in the Tate case, as their centres have equal valuation.

Here is the justification for (1). Normalize the Fermat tuple by a surviving coordinate and write $L$ for its total sum in characteristic zero. The Fermat identity makes $R(1+R)$ up to sign the cube of the reduction of $L/3^{1/3}$. Logarithmic or ordinary differentiation gives $dR=0$. Thus each vertex costs a positive multiple of three in degree, and for three vertices the degree is three apiece. For an invariant disc the finite image of $I$ on its residue coordinate acts by translations. All normalized ratios and the scaled sum are invariant, by the local lifts over tame constants and the trivial residual action on roots of unity of order a power of three. If the translation group is nontrivial, the same cube proof works in its invariant field, rational with coordinate $\prod_{a\in G}(T-a)$ for the translation group $G$. Thus $|G|=3$ and $A$ is a degree-one function of that coordinate. The translation quotient is unramified in all finite directions, with its unique pole at infinity. If the action is trivial, the orders of the scaled sum on the residue line are multiples of three. In fact each finite direction is then $I$-stable, and all zeros and poles in that open disc have orbit sizes divisible by three, since an $I$-fixed point would supply a tame centre. Use the open-disc order formula and then the degree-zero divisor relation for the infinite direction. Hence $R(1+R)$ is a ninth power, and applying the derivative test after taking cube roots makes $A$ a cube, as asserted.

No further nonconstant projections except opposite-pair projections can lie in a finite direction of these vertices. The other members of the same orbit, if any, are disjoint, and the inner additive component is outside these charts.

## 2. Counting poles in an open direction

Fix one of the vertices and one of its finite open directions $\delta$. On that open disc let $P_\delta,Z_\delta$ count poles and zeros of $u$ respectively and put
$$
 K_\delta=\sum_{x\in\delta}\max(0,-\operatorname{ord}_x r_1,
                -\operatorname{ord}_x r_2,-\operatorname{ord}_x r_3).
$$
These counts are with multiplicities and on a single lifted chart. Set $b=\min(0,v(r_1),v(r_2),v(r_3))$ at the vertex. Divide all four coordinates by a constant of value $b$ and call the resulting nonzero reductions $y_i$, retaining their common scaling. Let $N_\delta$ be the sum of the projective degrees of nonconstant reductions strictly inside $\delta$. Then
$$
              K_\delta=N_\delta-\min_i\operatorname{ord}_\delta y_i .
                                                                    \tag{2}
$$
Indeed take a generic linear form in the four affine coordinates. Its poles in the disc total $K_\delta$, since the finitely many leading coefficients of poles do not cancel. Its normalized reduction has order equal to the minimum in (2). Its zeros in the disc total $N_\delta$ by the residue-degree calculation of `hyperplane.md`, §2, applied with the boundary vertex included among the finitely many attachments. The open-disc order rule proves (2).

Every nonconstant projection inside $\delta$ is on an opposite-pair line and therefore costs its projective degree in nonconstant reductions of $g$ with $v(g)=0$. If $v(g)>0$ at the boundary this gives
$$
                           N_\delta\le Z_\delta.                \tag{3}
$$
To see it, pull back a generic nonzero unit value of $g$. Its preimages in $\delta$ cost exactly $Z_\delta$ since $g$ has $Z_\delta$ poles and its difference from such a value has constant nonzero reduction at the boundary. If $g$ has no zero or pole in $\delta$ and $v(g)\ne0$ at the boundary, $N_\delta=0$ since the absolute value of $g$ is constant throughout the disc.

## 3. The coordinate line with $x_4\ne0$

Reorder the three coordinates so that $r_1$ vanishes in reduction and $\bar r_2=R,\ \bar r_3=-1-R$. Here $v(g)>0$. In a finite direction above $A=0$ or $A=-1$ the minimum in (2) is zero, hence $K_\delta=N_\delta\le Z_\delta$. One surviving $r_i$ has order $3m$ in residue and the other has order zero. The order of the leading scaled reduction of $r_1$ is at least $-K_\delta$, by counting its actual poles. Thus
$$
   2(P_\delta-Z_\delta)=\operatorname{ord}_\delta(\text{scaled }g^2)
             \ \ge\ 3m-K_\delta,\qquad 2P_\delta\ge3m+Z_\delta. \tag{4}
$$
In the first row of (1) each of the three discs has at least one such finite direction with $m=1$. In the second row at least one of the two values has three finite preimages with $m=1$. In both cases (4) requires at least six poles. In the last row at least one finite direction has $m=3$, so $P_\delta\ge5$ and is divisible by three by the $I$-orbit argument. This also needs six poles. All three bounds contradict $\deg u=5$.

## 4. The coordinate line $x_4=0$

Here $v(r_i)=b<0$ for all three indices, and $v(g)=3b/2$. The leading scaled reduction of $g$ is constant. For three vertices the ratios of $y_i$ are cubes, hence $y_1y_2y_3$ is a cube and the same is true of the leading reduction of $g$. If nonconstant, it costs at least three per vertex, impossible in degree five. These costs concern a fixed Gauss valuation of the $g$-line, as all conjugate vertices have equal $v(g)$. With a nontrivial translation group the identical product argument works in the invariant field, so a nonconstant reduction would cost at least nine. With trivial translations the ratios are ninth powers and each $y_i$ is itself a cube by the open-disc orbit argument. Thus the product is a ninth power, giving the same conclusion.

Moreover $v(g)\ne-1/2$. The full inertia group preserves the unique wild orbit of projective degree nine on the target, by the rational structures and independence from the chosen lift. Its stabilizer of a vertex has index one or three. Such a subgroup cannot lie in the index-two group fixing $\sqrt3$. If $v(g)=-1/2$, an inertia element stabilizing the vertex and negating $\sqrt3$ negates the nonzero constant reduction of $\sqrt3g$, impossible since inertia fixes the residue constants.

The leading scaled reduction of $t$ is constant as well. Indeed the unnormalized Fermat sum $1-t$ has value $b+1/3$ and its leading reduction cubed is, up to a scalar, $y_1y_2y_3$ by the Fermat identity. This gives a nonzero constant. The value $b+1/3$ is nonzero by the preceding paragraph, so there is no exceptional cancellation in $t$.

Reorder the coordinates and put $y_2/y_1=A^3,\ y_3/y_1=-1-A^3$. Since the product is constant,
$$
       (y_1,y_2,y_3)=\frac{c}{A(1+A)}(1,A^3,-(1+A)^3)
                   \quad (c\ne0\ \text{constant}).
$$
For every finite direction over $A=0,-1,\infty$, the minimum order in (2) is therefore $-m$. I claim such a direction contains a zero of $u$. If it has none it also has no pole by constancy of the scaled $g$ reduction. Then $N_\delta=0$ and $K_\delta=m$. Throughout the disc $v(g)$ remains fixed and different from $-1/2$, so $s$ never reaches either sign $1,-1$. Also $u$ has no zero or pole. By the divisor formula for $t$ in `paper/signeddegrees.tex`, §4, its zeros and poles there count $2o$ and $p$, where $o$ counts intersections with $O$ and $p$ with $\widehat P+\widehat{-P}$. These counts balance since scaled $t$ has constant reduction. The local pole formula in `hyperplane.md`, §1 gives
$$
                       m=K_\delta=o+p=3o .
$$
This is impossible for $m=1$. For $m=3$ in the last row of (1), $o$ is itself divisible by three because the direction is $I$-stable without any tame point. This proves the claim.

In the first row of (1) we need a zero of $u$ in at least two finite directions per vertex, totalling six. In the second row at least two values have three finite preimages, again totalling six. In the last row at least two finite directions require at least three zeros apiece by the same orbit argument. Thus this line also contradicts $\deg u=5$.

This eliminates the last orbit in either local case.
