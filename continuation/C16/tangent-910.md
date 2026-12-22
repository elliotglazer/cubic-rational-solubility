# Removing the two toric splitting hypotheses at 9/10

Use [the actual-mark argument](../C09/actual-mark.md) at $a=9/10$. This refinement uses the function suggested by C09,
$$
             B'=-\frac{9A_1}{2a(x+1)}
                =-\frac{3(13x+1)}{2(x+1)} .
$$
For this variant keep the earlier restriction that every ramification index over $2,3,103$ be prime to three and **make no assumptions over seven or thirteen**. Instead assume a single place of $k$ over $103$ and that $x$ avoids the common reduced zero of the $A_i$ at every place over $127$. The latter holds, in particular, if $f=v(x^2-1)$ has nonpositive valuation there. We prove the same impossibility of a genuine mark on these scalars.

## Tame support and the two toric types

Retain the notation $r,s$ of that argument. Use $\mathcal P$ for all places outside $2,3,103$ with $3\nmid v(T)$, **including** any such places over seven and thirteen. This last inclusion is important when $\Theta$ becomes a cube in an extension. At either toric prime $D$ is already a cube over the rational completion, since $a\equiv\pm3$ and $D\equiv\pm216$. If $3\nmid v(T)$, the residue of $x$ is a root of $H_a$, which avoids $\pm1,\infty$ and hence all the reduced zeros of the $A_i$. The computations for the ordinary places of $\mathcal P$ therefore apply without change. In particular $U,W$ are cubes, $\Theta$ is a cube, and the lower central reading is $\pm\kappa(w)$ with the same sign as at the other places of $\mathcal P$.

Use $\mathcal T_7,\mathcal T_{13}$ for the remaining places over seven and thirteen. The characters $s,r$ are unramified there by the first elliptic condition, and all the relevant elliptic two-layer Kummers are unramified. Thus the same global three-Weil cup at all wild and tame places gives
$$
             \sum_{\nu\in\mathcal P}\operatorname{inv}_\nu
                        (\kappa(w)\cup s)\ne0.                         \tag{1}
$$

The two order relations in the original proof still hold at $\mathcal T_7,\mathcal T_{13}$. There are two additional relations, all taken modulo three:
$$
 \begin{array}{c|cc}
        &v(W)&v(B')\\ \hline
    \mathcal T_7 &v(U)&v(w)\\
    \mathcal T_{13}&-v(U)&-v(w)+v(U).
 \end{array}                                                       \tag{2}
$$
Indeed at seven $B'$ is a unit constant times $\omega+(1-\omega)w$ with $\omega=7/13$. For $v(w)>0$ the parameter equation gives the congruence, for $v(w)<0$ the second summand dominates, and at $v(w)=0$ the factor is a unit. Replacing $(a,x)$ by $(-a,-x)$ sends $(w,W,B')$ to $(1/w,1/W,-B'W)$, proving the second row. In both rows $3\mid v(U)$ implies $3\mid v(w)$.

Whenever $3\nmid v(U)$ we also have $T\sim1$. Indeed $x$ must reduce to $\pm1$ or $\infty$, and the corresponding values give $T\sim D^2$, including the cube of $ax$ at infinity. Let $\nu_0$ be the fixed sign converting the ratio of the raw $e,t$ coordinates to that of the marked coordinates. Then
$$
                   s=-\nu_0 r\quad\text{on }\mathcal T_7,\qquad
                   s=\nu_0 r\quad\text{on }\mathcal T_{13}              \tag{3}
$$
at these places. To see this directly, at seven $r_1$ is a unit cube and $r_2$ has positive valuation. For any ordinary point on the genus-two curve over any local extension, if $v(z)\le0$ then $z-r_2\sim z$ and the equation forces $z-r_1$ to be a cube. If $v(z)>0$ then $z-r_1$ is a cube, so again $z-r_2\sim z$. Thus the second raw reading is the inverse of the first. The roles exchange at thirteen. Tracing divisors gives (3).

## The auxiliary classes away from the toric sites

We check $W$ and $B'$ paired with $r$. At three $r$ is a multiple of $d$. After rotating by $\sigma x=(x-3)/(x+1)$ the depth argument in the mixed-obstruction note gives $w_3(x)\le-1$, with $w_3(3)=1$. In this position
$$
       B'=-\frac{39}2\left(1-\frac{12}{13(x+1)}\right)
                      \sim -39/2,\qquad W\sim7/13.
$$
The identities $B'(\sigma x)/B'(x)=W$ and $W(\sigma x)/W(x)\sim D^2$ show that both classes come from $\mathbf Q_3$ even before rotation. The cubic pairing of any two such classes over $K_3$ is zero by the involution. It remains zero after restriction.

At two put $y=x+1$ and use the two ratios
$$
               R=\frac{13y-12}{y},\qquad S=\frac{7y-26}{y-2}.
$$
They satisfy $B'=-3R/2$, $W=S/R$ and
$$
                   (3y+7)RS\sim D^2
$$
by the parameter equation. If $w_2(y)\le0$ both ratios are rational modulo cubes by comparing to $13,7$, respectively. If $w_2(y)>0$ the product is rational modulo cubes since $3y+7\sim7$. At least one ratio is rational modulo cubes as well, namely $R\sim13$ if $w_2(y)<2$ or $S\sim13$ if $w_2(y)>1$. Thus both $B',W$ come from $\mathbf Q_2$ modulo cubes, hence lie in $\langle D\rangle$. They pair trivially with $r$ since $D,r\in K(T)$. The displayed product is used only when $3y+7\ne0$, automatic for positive $w_2(y)$.

Outside $2,3,7,13,103$ and $\mathcal P$ both $W,B'$ are unramified. For $W$ this is in the original argument. For $B'$ use $-9(A_1/a)/(2(x+1))$. Away from five and $127$ the zeros and poles of the parameter function are pairwise distinct in residue. The parameter equation gives order divisible by three at any single such root or pole. At $127$ we excluded the common root, and at five the normalized $A_i/a$ have distinct reduced roots, so the same argument applies. At the specialization $v=0$ the denominator and $A_1/a$ at the allowed zero of $A_0$ are units outside the excluded sites.

On $\mathcal P$ both classes are cubes. For $B'$ at a residue root away from five substitute $a=-27(x^2-1)/(x(x^2-9))$ to get
$$
                       B'=\frac{(x-3)^3}{U}
$$
in residue. At five the normalized $A_1/a$ may vanish in residue at $x=3$. Replace it there using $(A_0/a)(A_1/a)(A_2/a)\sim x^2-1$, valid since $D$ is a cube. In each of the three cases the resulting representative has nonzero rational residue, hence is a cube. The assertions on $W$ are the local computations of the actual-mark note.

At $103$, the parameter equation forces reduction to one of the three zeros or three poles of its right side, since the order of $p^2$ is prime to three. By rotation, $W\sim\omega$ modulo $\langle D\rangle$ since $W$ has that value at both $x=-3/a$ and $x=\infty$. The unit $\omega=7/13$ is not a cube at $103$, as $\omega^{34}\equiv56\bmod103$. It remains a noncube at every place in question by the single-place and degree hypotheses. Moreover $r\in\langle D\rangle$ there, since $D$ has valuation prime to three and lies in the local first elliptic line containing $r$.

## Reciprocity

Write $[B,c]_S$ for the sum over a set $S$ of the local invariants of $\kappa(B)\cup c$. Exactly as in the original argument, reciprocity of $U,W$ paired with $s$ and (2) show
$$
               [U,s]_{\mathcal T_7}=[U,s]_{\mathcal T_{13}}=0.
$$
There is no conclusion here on individual toric places. But (2) and (3) imply
$$
                [W,r]_{\mathcal T_7}=[W,r]_{\mathcal T_{13}}=0.
$$
Hence by reciprocity of $W$ against $r$ and the preceding checks, its total over $103$ also vanishes. The two places of $L$ above the single place of $k$ are exchanged by conjugation, with equal local invariants since $W$ and the additive $r$ descend to $k$. Thus both individual invariants vanish. The unramified noncube $\omega$ pairs nontrivially with the ramified line of $D$, so $r=0$ at these places.

Now reciprocity of $B'$ against $r$ leaves only the toric sites. By (2), (3) and the vanishing of the two $U$ totals this gives
$$
 0=[B',r]_{\mathcal T_7\cup\mathcal T_{13}}
           =-\nu_0 [w,s]_{\mathcal T_7\cup\mathcal T_{13}} .
$$
At sites with $3\mid v(U)$ all the orders used in this equality vanish modulo three, so no slope relation was assumed there. Reciprocity of $w$ against $s$ now contradicts (1), as required.

The extra condition at $127$ is automatic if $f$ has nonpositive valuation, because every $A_i$ would have positive order at the excluded residue, whereas $p$ and $x^2-1$ would be units. Thus the same approximation argument gives infinitely many degree-seven examples without imposing any constraints at seven or thirteen. The obstruction pertains only to the line mark on these tangent twists.
