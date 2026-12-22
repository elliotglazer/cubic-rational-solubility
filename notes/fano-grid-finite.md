
# A finite-group alternative to killing the entire second neighbor

Proof for audit, 22 December 2026. Read with fano-grid-third, fano-grid-height, fano-omitted-axis and the simultaneous primary preparations. This note proves the finite implication, including the classification of the ordinary and secondary tests that must have been controlled. It does not prove that the indicated preparations exist.

## 1. Data

Use $J_1,J_2,J_3$ for three successive principally polarized neighbors in the full elementary rotation case with independent sign. Use $\lambda^2=-3$ and $\chi$ the quadratic sign. All statements concern the final twist. Put
$$
 A_i=\Sha(J_i)[3^\infty],\qquad B_i=\Sha(J_i^\chi)[3^\infty],
 \qquad f_i:A_i\to B_i,\qquad g_i:B_i\to A_i
$$
with $f_i,g_i$ given by multiplication by $\lambda$. Assume finiteness, so that these groups have perfect alternating pairings and the two maps at each index are adjoints up to sign. Between neighbors use
$$
 r:A_1\to B_2,\quad p:B_1\to A_2,\quad s:B_2\to A_3
$$
again multiplication by $\lambda$. Reverse maps are given by the same formula with source and target reversed. Opposite composites are $-3$. These are integral morphisms on the common isogeny space. In particular $r g_1=f_2p$. A sign change of one adjoint has no effect on the argument.

Write $\Sigma_{A_i},\Sigma_{B_i}$ for first Selmer groups with coefficients $J_i[\lambda],J_i^\chi[\lambda]$, and use the same symbols for the gauge complements once normalizations are specified. The ordinary pairing is the pullback of the corresponding alternating pairing on $\ker f_i,\ker g_i$. In particular on $B_i$ the image of its radical in the finite group is
$$
                       R_{B_i}=\ker g_i\cap f_i A_i.
$$
Indeed $(\ker g_i)^\perp=\operatorname{im} f_i$. This also holds after passing to the gauge complements since the deleted classes are Kummer. Use $R_{A_i}$ similarly.

The successive lattice bases, with the common middle $E$, are
$$
                 (u,E,v),\qquad(H,E,Z)=(\lambda u,E,v/\lambda),
             \qquad(H_3,E,Z_3)=(\lambda H,E,Z/\lambda).
$$
Assume these coordinates as in fano-grid-height §2, with residual modules split as the displayed pieces, $E$ trivial and the plane of sign $\chi^i$ on $J_i[\lambda]$. We only use the third neighbor in Case II below.

We write $a$ for the three independent rotation characters, $N$ for the chosen diagonal marking, $d$ for the nonzero gauge-normalized sign character of the mark. For Selmer cocycles on the first neighbor use
$$
                   x=(Na,d u),\qquad X\bmod\lambda=x,
$$
where $X$ is a locally Kummer two-layer cocycle on $J_1^\chi[3]$. Overloading notation for the corresponding images in the finite groups, $X\in B_1[3]$ and $g_1X=x$. We assume:

1. The ordinary pairing on the negative gauge complement $\Sigma_{B_1}$ is nonsingular.
2. On $\Sigma_{B_2}$ the ordinary radical on the actual gauge complement is either $\langle dH\rangle$ (Case I) or $\langle dH,dZ\rangle$ (Case II).
3. In Case I the finite group $R_{A_2}$ is zero. In Case II its dimension is at most one. The corresponding bounds on the first Selmer dimension suffice.
4. In Case II the scalar pullback for the ordinary-coefficient line $H_3$ in $\Sigma_{B_3}$ is zero. The ordinary radical of $\Sigma_{A_3}$ has **no** member with $Z_3$-coordinate $d$. The last assertion may be imposed on the gauge complement: it is enough that every positive torsion Kummer with zero $Z_3$-coordinate on the gauge inertia have zero $Z_3$-character. In these coordinates this holds since $H_3$ is preserved through the first digit, the two positive torsion Kummers correspond to the plane, and the $Z_3$-reading on the gauge is exactly the $Z_3$-coefficient of that torsion point.

The additional required secondary outputs are specified next.

## 2. The actual secondary tests

Let $\mathcal T$ denote the ordinary radical in $\Sigma_{A_1}$ on the gauge complement, restricted to classes whose $u$-coordinate is zero. We require
$$
 \operatorname{CT}_{B_1}(X,\lambda z)=0 \quad(z\in\Sigma_{B_1}),\qquad
 \operatorname{CT}_{B_1}(X,Y_y)=0 \quad(y\in\mathcal T),          \tag{1}
$$
with $\lambda z$ denoting the kernel-layer inclusion and $Y_y$ any one locally Kummer two-layer lift of $y$. Such lifts exist by the ordinary radical criterion and adjustment by divisions of global Kummer classes.

Indeed if $y_0$ is any member of the ordinary radical, its image in $A_1$ is $g_1Y$ for $Y\in B_1$ and $-3Y=f_1g_1Y=0$. Thus $r y_0=f_2pY$ belongs to $R_{B_2}$ as $-3pY=0$. On residual cocycles $r$ kills $E,v$ and sends $u$ to $H$. The actual Selmer representative $r y_0$ is therefore a pure $H$ cocycle and normalized on gauge inertia. It is in the **Selmer** radical, because this radical is just the preimage of the finite one. Hypothesis 2 proves that $(y_0)_u$ is a scalar multiple of $d$. Subtracting the corresponding multiple of $x$ yields a member of $\mathcal T$. This uses no information on the Mordell–Weil rank. It applies equally when $dH$ is a Kummer class.

For every $Y\in B_1[3]$, $g_1Y$ lies in $R_{A_1}$, so the preceding description gives a representative modulo the span of $x$ belonging to $\mathcal T$. Since the pairing is alternating, (1) now proves
$$
   \operatorname{CT}_{B_1}(X,B_1[3])=0,\qquad
    X\in 3B_1,\qquad
    x\in 9A_1,\qquad
    dH=r x\in 9B_2.                                              \tag{2}
$$
Here $(B_1[3])^\perp=3B_1$ by perfect duality. Also $B_1=\ker g_1\oplus f_1A_1$ by hypothesis 1, hence $g_1B_1=3A_1$. This establishes all four assertions.

For the cubic variation of fano-grid-third the only possible change in $\mathcal T$ from the plane-only setting is an $E$ term from a positive growth. A precise sufficient condition is that each $y\in\mathcal T$ be
$$
                        y=(m_y,e_y v)
$$
where $m_y$ has no inflated part except that contained in the chosen mobile projections, and an element with $m_y\ne0$ has some pure middle reading over the line field pairing nontrivially with $\operatorname{im}N$. This follows in particular when the only new freedom is a free positive middle class with the chosen private middle readings and the surviving inflations with zero $u$-coordinate are zero by the inert axes.

Under that condition the cubic tests separate $\mathcal T$ modulo $\langle d v\rangle$. In fact formula (6) there with $i_g,i_h,e_1$ gives
$$
     (Na)(g)\cdot m_y(h)-(Na)(h)\cdot m_y(g)
                         \ \pm\ (d(g)e_y(h)-d(h)e_y(g)).
$$
On the exponent-three abelian quotient of the sign field the first summand involves only positive characters, the second only negative. Project both variables to the positive part. If $m_y\ne0$, the reading just specified for $h$ with $a_h=0$ and a suitable $g$ give a nonzero answer. With $m_y=0$ the second part only misses $e_y$ proportional to $d$. Thus the same quadratic, linear and exceptional tests as in fano-grid-third suffice, **provided** their simultaneous private readings and preservation conditions include this mobile positive class. This is a criterion for those preparations, not a proof of them.

## 3. The third-neighbor exclusion

In Case II we claim that the finite image of $dZ$ satisfies
$$
                           dZ\notin \lambda^3 A_2.              \tag{3}
$$
Here the notation $\lambda^3$ means the three successive maps on the fixed lattice with alternating coefficient signs. In particular (3) rules out the possibility that $dZ$ is Kummer, not only a nonzero deep class.

Suppose otherwise. Choose a preimage $a_0\in A_2$ with $\lambda^3a_0=dZ$. Then $b_0=f_2a_0$ is killed by $\lambda^3$, since $\lambda(dZ)=0$. Take a Selmer lift of $b_0$ with three layers in $J_2^\chi[\lambda^3]$. Its reduction to the first layer equals the given cocycle $dZ$ up to a global Kummer. Subtract the differential obtained by dividing the rational point responsible for this difference by $\lambda^3$, then a coboundary of lifted coefficients, so the reduction is literally $dZ$. These changes keep the finite image $b_0$ and the Selmer condition. This argument is also valid with $a_0=b_0=0$ when $dZ$ is Kummer.

Write the numerator of the resulting cocycle as $dZ+\lambda y+\lambda^2 z$ modulo $\lambda^3$ with any coefficient lifts. Under $s$ the new numerator in the third lattice, in the same denominator, is
$$
        \lambda H_3\, y_H+\lambda^2(d Z_3+y_E+z_H H_3).
$$
Thus multiplication once more by $\lambda$ gives the first-kernel cocycle $y_H H_3$ on the negative grade. It is locally Kummer by functoriality. The ordinary-coefficient line $H_3$ is a residual direct summand, so its cohomology injects, and the assumed scalar cut shows $y_H=0$ as a character. In particular it is literally zero modulo $\lambda$. We can use lifts with that coordinate zero, absorbing any higher term into $z_H$.

Consequently the image by $s$ is already a first-kernel cocycle on the positive grade, locally Kummer since its image in local Weil–Châtelet cohomology is zero. Its $Z_3$-coefficient is exactly $d$. Its finite image is in $g_3 B_3$, since $s b_0=s f_2 a_0=g_3 s^\chi a_0$. It belongs to the ordinary radical, contradicting hypothesis 4. This proves (3).

## 4. The short finite argument

For clarity set $L=A_2\oplus B_2$ with the sum pairing and $t$ the operator interchanging the grades by $f_2,g_2$. Then $t^2=-3$ and the adjoint of $t$ is $-t$, up to the harmless simultaneous sign convention. Put
$$
                        L_n=\ker t\cap t^{n-1}L.
$$
Thus $L_2=R_{A_2}\oplus R_{B_2}$. The quotient $L_n/L_{n+1}$ has a perfect pairing given on $v=t^{n-1}u,\ w\in L_n$ by $\langle u,w\rangle$. Indeed $u$ can be taken in $\ker t^n$, and changing it by $\ker t^{n-1}$ gives no contribution. The left radical condition is $u\in tL+\ker t^{n-1}$ by orthogonality to the intersection defining $L_n$. This gives exactly $v\in L_{n+1}$. Swapping the two inputs gives the corresponding right assertion.

In odd $n$ the pairing is alternating within each grade, forcing even dimensions in both. In even $n$ it pairs opposite grades perfectly, forcing equal dimensions. All these vector spaces are over $\mathbf F_3$ and vanish eventually. Thus $\dim R_{A_2}$ and $\dim R_{B_2}$ agree modulo two.

In Case I both are zero by hypotheses 2–3 and this parity. In Case II, if $R_{B_2}$ has dimension two, its two named generators are independent and $R_{A_2}=0$. Then $L_2$ consists of a single pair lost simultaneously at some odd level $n\ge3$. By (2) the nonzero $dH$ is in $L_5$, hence so is $dZ$, contradicting (3). Thus $\dim R_{B_2}\le1$. Since (3) implies that $dZ$ is nonzero and not in $L_4$, there is one dimension on each grade and both must be lost at level two. It follows that in both cases $L_3=0$. Nilpotence of $t$ now gives $t^2L=0$, so in particular $3B_2=0$.

The reverse maps immediately give $9A_1=0$ and $9B_1=0$. By the nonsingular ordinary pairing on $\ker g_1$,
$$
              f_1(3A_1)\subseteq f_1 A_1\cap\ker g_1=0 ,
             \qquad 3B_1=0 .
$$
The inclusion uses the exponent bound just proved. Thus (2) gives $X=0$ in $B_1$. In particular the actual two-layer lift is a global Kummer, a stronger conclusion than $x=0$ in $A_1$. The return to the original fivefold can be made by the two-layer transfer in fano-omitted-axis §9 under its initial scalar-cut hypothesis, without requiring a final scalar cut at any omitted-axis operation.
