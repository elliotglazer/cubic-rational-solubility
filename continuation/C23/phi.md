# C23. Universal alternating primitive and the deep third middle entry

Use **$\lambda=\zeta^2-\zeta$** and the cochain frame of C29/generic.md, including its normalized first matrix and formula (1) for the second $g$ column. This note assumes those identities and the signed Picard comparison. The letters $A,B,C$ denote normalized matrix digits. The coordinates of the third $g$ column are $\phi=C_{eg},\xi=C_{fg},\psi=C_{gg}$ as in C23/triple.md. The signs here use this specified $\lambda$.

Consider the deep place $K=\mathbf Q_3(\zeta)$ with $v(\lambda)=1$, $n=v(y)=v(x-1)\ge6$, and $v(s-1),v(u-1)\ge4$, for $s^3=x-y$ and $u^3=x/(1-y)$ with $s$ rational and $u\bar u=1$. Assume $[y]=-[x-1]\in\langle[\zeta]\rangle$, the cross-ratio cube condition, and $\beta_K=0$ in the indicated frame. The first $g$ column of $A$ is zero, $\rho=b=0$ locally, and $\phi$ is an additive character in this frame. Then $3\mid n$ and $n\ge9$. Put
$$
               c_*=(u-1)/\lambda^7\pmod{\lambda}\in\mathbf F_3 .
$$
With $K'=K(\sqrt[3]{\zeta})$ one has
$$
   \boxed{\quad\phi|_{K'}=2[1+c_*\lambda^3]|_{K'} .\quad}
$$
Consequently $\phi$ differs from this unramified class over $K$ by a multiple of $[\zeta]$. In the situation $\psi_K\in\mathbf F_3^\times[3]$ of C29/reciprocity.md the invariant of $\phi\cup\psi$ is **zero if $n\ge12$ and nonzero if $n=9$**. This is only the local value. It does not exclude global cancellation.

## 1. A universal primitive

Work over $K_0=\mathbf Q(\zeta)$ on the rational two-parameter open of C29/generic.md §1, before imposing the cross-ratio cube. Write $p=[s]$, $a=[\zeta]$, and
$$
 D_i^\circ=u-\zeta^i s,\quad E_i^\circ=us-\zeta^i,\quad
 C_i^\circ=u+\zeta^i,\quad S_i^\circ=s+\zeta^i.
$$
Omit the circle for classes. Let $d,r,c,S$ denote the four unweighted sums and $d_1,r_1,c_1,S_1$ the sums with weights $i$ respectively. Use
$$
 N=A_{ee}=d+r+c,\quad M=A_{ef}=r-d,\quad
 b=d_1+r_1+c_1,\quad \beta=-d_1+r_1+S_1-a.
$$
Then $\partial\phi=-N\cup b-M\cup\beta$. Indeed only products of the first matrix with the second $g$ column enter at this order. Addition of the second column itself has its first possible carry at order four.

Put $\operatorname{St}(t)=[t]\wedge[1-t]$. With indices taken modulo three, set
$$
 U_H=\sum_{i=0}^2\operatorname{St}\left(\frac{H_i^\circ}{H_i^\circ-H_{i+1}^\circ}\right)
 \quad(H=D,E,C).
$$
There is the following exterior identity with **no relation imposed** on the twelve classes:
$$
 \begin{aligned}
 -N\wedge b-M\wedge\beta
   ={}&U_D+U_E-U_C\\
     &+\sum_{i,j=0}^2j\left\{
       \operatorname{St}\left(\frac{C_i^\circ}{\zeta^{i-j}S_j^\circ}\right)-
       \operatorname{St}\left(\frac{s C_i^\circ}{\zeta^i S_j^\circ}\right)\right\}.
 \end{aligned}
$$
For verification $U_H=h\wedge h_1-h\wedge a$ for the corresponding unweighted and weighted sums $h,h_1$. This follows by subtracting $(i-1)a+[\lambda]$ from both consecutive entries, and also subtracting $p$ for $H=D$. In the two remaining terms the differences of numerator and denominator are $D_{i-j}^\circ,E_{i+j}^\circ$. The weighted double sum expands to
$$
 -c\wedge(d_1+r_1)-(d+r)\wedge c_1+(d-r)\wedge S_1-(r+c)\wedge a .
$$
This proves the formula by expanding the left side. The companion phi-check.py verifies the whole formal identity.

Realize the exterior product by the alternating cup. For each $t$ use the cochain $K(t)=-2F(t)-XY$ of C29/characters.md §4, with $X=[t],Y=[1-t]$ now characters and $\partial F=Y\cup X$. Let $P$ be the corresponding weighted sum of these $K(t)$'s. Then
$$
                         2\phi-Nb-M\beta-P
$$
is an ordinary character on the two-parameter open, with pointwise products in the formula. All the cochains factor through its fundamental group, since the radicals in each term use units there and the normalized Tate representation is lisse there. Thus the character is the Kummer character of a constant times powers of $s,u$ and the twelve factors. This uses only unique factorization in $K_0[u,s]$ and unramifiedness elsewhere. It permits any consistent choices of radical branches in the primitives. Likewise $K(t)+K(1-t)$ is a character on this open. Hence one may reverse any of the Steinberg terms, with a minus sign, at the cost of changing just the ordinary character.

## 2. Depth bounds and a symmetric comparison fiber

Write $k=v(s-1)$ and $l=v(u-1)$, allowing infinity. Finite $k$ is even and finite $l$ odd by the norm-one condition. Since $[y]\in\langle[\zeta]\rangle$ we have $3\mid n$. The expression for $\beta$ is the negative of the class of
$$
   \frac{\zeta(u-\zeta s)(us-\zeta^2)(s+\zeta^2)}
                   {(u-\zeta^2s)(us-\zeta)(s+\zeta)}.
$$
The numerator minus denominator is $(\zeta-1)s(s-1)(u^2-u+1)$ by expansion, and the denominator has depth two. Thus $k=4$ would give a nonzero unramified class of exact depth three, contradicting the hypothesis. Hence $k\ge6$. Since $n=2+\min(k,l)$, $n\ge6$, and $l\ne k$, the only possible value below nine was six. Thus $n\ge9$, $l\ge7$, $k\ge8$. In particular $c_*\ne0$ exactly for $n=9$.

Compare this fiber with
$$
                    u'=1,\qquad s'=1+2\lambda^{10}.
$$
Here $x'+y'=1$ and $y'=(1-s'^3)/2=\lambda^{12}(1+O(\lambda^{10}))$ is a cube. This is still in the smooth open. On both fibers the local classes of all the factors over $K'$ are **identical**, and belong to the span of $[2],[3]$. To check this, $s,u$ are cubes, $C_0,S_0$ have class $[2]$, and $C_i,S_i$ for $i\ne0$ have class $[1+\zeta^i]=0$ over $K'$. The factors $D_i,E_i$ for $i\ne0$ have class $[1-\zeta^i]=[\lambda]$ over $K'$. Their products have class $[3]$. The two unweighted products $u^3-s^3$ and $u^3s^3-1$ have class $[2]$ there by the assumptions on $y,x-1$ and $1+u^3$. Thus $D_0,E_0$ both have class $[2]-[3]$. In particular the ordinary character ambiguity of §1 gives zero on taking the difference of these two localizations. All of $N,M,b,\beta$ vanish over $K'$.

On the second fiber $T\mapsto1-T$ is an involution preserving the curve, commuting with the deck, and acting by $(12)(34)$ on the labels. Thus the first and second normalized matrices both vanish over $K'$. For the second, the $g$ column vanishes by the formulas, and the remaining skew entry between $e,f$ is zero since the involution has opposite eigenvalues there and the first matrix is zero. Consequently the third matrix commutes with the residual involution, implying $\phi'=0$. On the original fiber the deep signed $\phi$ is well defined over $K$ up to a multiple of $\alpha$ when completing the lift of $g$ at the next digit. This vanishes over $K'$. In detail, preserving that lift through $\lambda^2$ up to its own line and changing its next digit alters the third $g$ column over $K'$ by zero because the first matrix and the second $g$ column are zero there. Transport by the fundamental group of the open preserves this lift through $\lambda^2$ by the universal zero first $g$ column.

## 3. Comparing the primitives

All remaining comparisons can be made modulo the span $V=\langle[2],[3]\rangle$ over $K'$. This is a space of **odd characters**, since these Kummer elements are rational. The character $\phi|_{K'}$ is additive, hence fixed under the involution over $\mathbf Q_3$. This uses the specified signed lift and the vanishing $\rho=b=\beta=0$ at $K$. The second comparison gives zero. Thus projection to the additive sign at the end removes $V$.

For a term with argument $t$, set $z=(1-\zeta T)(1-\zeta^2T)^2$ with $T^3=t$, and similarly $z',T'$ on the second fiber. The two inputs $X,Y$ are the same over $K'$ for both fibers and belong to $V$. The difference of the two primitives restricts to $-2[z/z']=[z/z']$ over the common field cutting out $X,Y$, by the defining formula for $F$. If $z/z'$ equals a specified element of $K'$ times a cube in this field, the difference equals that specified character modulo $V$, by inflation-restriction. One can choose the roots $T,T'$ independently for this test. Rotating a root replaces $z$ by $z$ times a cube divided by $1-t$, a cube in the common field. Use throughout that elements of relative depth strictly above three in any of these fields are cubes, by the convergent logarithm in the normalization $v(\lambda)=1$.

* For $U_C$, each argument has valuation $-1$ and changes to relative depth at least seven. Choose $T'/T$ equal to one to depth at least five. Both factors of $z$ change to relative depth at least five, so the ratio is a cube.
* In $U_D,U_E$ at $i=1$ both arguments have unit values with residue $-1$. Their relative change has depth at least six, giving depth at least four after taking the root. The factors $1-\zeta^jT$ are units and again the ratio is a cube.
* In the mixed double sum one only needs $j\ne0$. Both arguments are units with relative change of depth at least seven. For $i\ne j$ in the first and $i+j\ne0$ in the second, $1-t$ has depth one. The three factors $1-\zeta^jT$ each have depth $1/3$. The root changes to depth at least five, which suffices. In the other cases reverse the Steinberg terms as in §1. Their new arguments have depth at least seven, hence the roots have depth strictly above two. In $z=1-(\zeta+2\zeta^2)T+O(T^2)$ the linear coefficient has depth one, so the ratios are again cubes.
* In $U_D,U_E$ keep the term $i=0$ and reverse $i=2$. The two small arguments for each family $H$ are now
$$
          t_0=\frac{H_0^\circ}{H_0^\circ-H_1^\circ},\qquad
          t_2=\frac{H_0^\circ}{H_0^\circ-H_2^\circ}=-\zeta t_0 ,
$$
with weights $1,-1$. They have depth $n-3\ge6$, and depth nine on the second fiber. For either family $t_0/\lambda^6$ has residue $c_*$, using $\lambda=\zeta(\zeta-1)$ and $k\ge8$. Since the residue field on the ground field is $\mathbf F_3$, $T_0/\lambda^2$ has the same residue. Also $-(\zeta+2\zeta^2)=\lambda\zeta$. Thus the class of $z/z'$ is that of $1+c_*\lambda^3$ for $t_0$ and $1-c_*\lambda^3$ for $t_2$. This uses the exact cube criterion above, including when the leading residue is zero. The latter class is the negative of the former.

The four signed contributions in the last bullet therefore total $4[1+c_*\lambda^3]=[1+c_*\lambda^3]$ modulo $V$. By §1 this is $2\phi$ modulo $V$. The indicated unramified character is additive, so sign projection proves the boxed formula. Restriction to $K'$ has kernel the cyclotomic line. This line pairs trivially with $[3]$ by global reciprocity over $K_0$ since both are unramified away from three, whereas the unramified line pairs nontrivially with $[3]$ by its valuation. This proves the assertion about the invariant.

The proof addresses the adjusted frame with vanishing $\beta_K$. In a sheared frame the precise raw third entry may change, and any application must use a coherent primitive or the same frame in the entire reciprocal sum.
