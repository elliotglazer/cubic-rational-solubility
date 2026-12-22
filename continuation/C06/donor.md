# C06 W. A completion with a nonzero pure pairing on the fixed character

Assume $d=-2,\ U=[-9],\ h=0$, $v_3(u)=2\bmod3$ and $w_3$ ramified. This includes $u=U$. Use the local CM identifications and displacement formulas of C07 §2 and §4.1, the cross duality in reversebridge:columns, the mixed-coordinate calculation of C27 `local-branches.md`, and the local pairing of C08 `branch.md`. No global specialization or finiteness assumption is needed here. The preceding local calculations are in [O–V](ramified.md).

Take one split completion
$$
    F=\mathbb Q_3(\theta),\qquad \theta^{16}=-3,\quad
    \pi=\theta^8,\quad \zeta=(-1+\pi)/2 .
$$
Thus $m=8$, $v_F(3)=16$, and the unit cutoff is $24$. Both signs are identified with cube classes by the chosen root. We use $W_+=W(c)$, $W_-=W(-c)$, $L=W_++W_-$, and $P$ the pure first local branch condition. Write $U_i$ for cube classes represented by $1+\mathfrak m^i$.

**Result.** There is a local conic profile with $\gamma=0$ satisfying all primary conditions and the actual local lower equality of reversebridge:equal. Moreover
$$
      \dim W_\pm=9,\qquad \dim L=11,\qquad
      \dim P=13,\qquad w\in P\setminus L.
$$
The local alternating form of C08 on $P$ pairs $w$ nontrivially with a class $\eta$ of depth two. One can make $\eta$ annihilate $w,u,U$ in the ordinary local cup tests. Thus $(w,0)$ is **not** forced in the unquotiented triple's local condition, even though it is forced on the quotient by U. The main use is to make a nonzero pure Cassels–Tate row available on the fixed character $w$. Globalizing the row together with the remaining tests is separate.

## 1. Explicit labels and actual paired points

Write $u=[9\cdot4^i]$, $W=\zeta^\epsilon\beta^r$ a representative of $w$ with $\epsilon=\pm1$, $\beta=(1+3\pi)/(1-3\pi)$, $i,r\in\mathbb F_3$. Put
$$
 t=\theta^{19}4^{-i},\qquad \rho=\theta^{-5},\qquad
 b=\frac{1-3\rho+3\rho^2}{W-t\rho^3},\qquad
 C=1+t b,\qquad \kappa=C-1.
$$
Then $[t]=-u$, $v_F(b-1)=4$, and $\kappa/\theta^{19}\equiv1$ to depth four. Take
$$
       c=[C],\qquad \gamma=0,\qquad M=c+[b],\qquad
       T=M-u,\qquad M_0=M+U .
$$
The companion test $c\in W(T)$ is given by the actual ratio $-C$, since $C\kappa$ represents $T$. The omitted-axis test is trivial.

Use the polynomial $B(x)=1-3x+3x^2+\kappa x^3$. By construction $B(\rho)=bW$. There is $\rho'$ with
$$
                     B(\rho')=b/W,\qquad v_F(\rho'-\rho)=-3.
$$
Indeed substituting $\rho'=\rho+\theta^{-3}z$ and dividing the difference by $\theta^8$ gives a linear polynomial in $z$ modulo $\theta$ with unit slope. The derivative contribution has valuation eight, the quadratic term has valuation at least ten and the cubic at least ten. The right side $b(W^{-1}-W)$ has valuation eight. Apply Hensel.

Choose $H=C(\rho/(1-\rho))^3$ and $H'=C(\rho'/(1-\rho'))^3$ on the two components. Since $1+H=B(\rho)/(1-\rho)^3$ and similarly for $H'$, these are actual ratios for the paired labels $M\pm w$, with first classes $c,c$ before taking the second negative. Their product $(1+H)(1+H')$ is a square because $(1-\rho')/(1-\rho)$ is near one. Thus the reverseconic inverse applies. The two ratios differ, so the fixed-character two-norm inverse of C08 applies as well. All choices of the final coordinates within the paired twists are permitted in the lower comparison below.

## 2. Scalar sum and the mixed middle map

In the increasing unit filtration the pivots of each $W_\pm$ are
$$
       8,\ 10,\ 13,\ 17,\ 19,\ 20,\ 22,\ 23,\ 24 .
$$
Indeed all of $U_{17}$ belongs to both by the Hensel observation of O, also at the top grade $24$ by the near-origin ratio or the unramified test of C27. For grade eight use the root $H_\sigma$ near $\zeta^2$ of $H^2+H+C^\sigma=0$, with $\sigma=\pm1$. For grades $10,13$ take $V=1+\theta^l$, $l=2,1$ respectively, and the solution of (P2) near $H=V^3$ with the appropriate label. Its scalar class has leading grade $16-3l$ since $v_F(1+2V^3)=3l$. The nine independent grades exhaust the scalar images by their local dimension.

The sum $L$ has the additional grades $11$ and $16$, and **no grade $14$**. To check this write $H_\sigma=\zeta^2+\Delta_\sigma$. The equation gives
$$
       \Delta_\sigma=\frac{C^\sigma-1}{\pi}
              +\frac{(C^\sigma-1)^2}{\pi^3}
              +O(\mathfrak m^{17}).
$$
Thus $H_+/H_-$ has depth eleven and $H_+H_-/\zeta$ has depth fourteen, with nonzero leading coefficient. The latter comparison also shows $w\notin L$ once the gap at grade fourteen is proved, since $\beta$ has depth twenty-four. At $V=1+\theta^l$ the two scalar classes have matched leading coefficients. Their difference starts at grade $19-3l$, by subtracting (P2) with the same $V$. For $l=1$ this gives the extra grade sixteen. For $l=2$ it gives grade thirteen, and cancellation with the grade-thirteen class from $l=1$ gives no grade fourteen. Explicitly,
$$
 s_{\sigma,l}(1+2V^3+V^3s_{\sigma,l})
                  =3V(1+V)+(1+V)^3(C^\sigma-1).
$$
For $l=1$ the leading numerator $3V(1+V)$ has no term one grade beyond its leading term, since $V(1+V)=2+3\theta+\theta^2$. The denominator also has no such term. The difference at $l=2$ is given by
$$
 s_{+,2}-s_{-,2}
      =\frac{(1+V)^3(C-C^{-1})}{1+2V^3+V^3(s_{+,2}+s_{-,2})},
$$
again with no term one grade beyond the leading term. Hence after cancellation the residue at fourteen is zero. These are the only possible cancellations before grade fifteen. Grade fifteen is removable by cubes. Thus $L$ contains $U_{16}$ and has dimension eleven, as claimed.

Put $D=F(\alpha)$, $\alpha^3=C$. In the notation of P, the depth of restriction from $F$ below nineteen is $R_D(b)=10+3b$. Above nineteen it is $48+b$. In particular the mixed test for the second projection need only be evaluated on $U_{17}\subset W_+\cap W_-$. Indeed U excludes every lower grade except possibly sixteen from the second projection, and neither scalar group contains grade sixteen. Its image on $U_{17}$ has dimension at most one. Here are details. The two middle displacements sum to a character over $F$ because the two middle shears are opposite. Thus the product of the two tangents over $D$ is the restriction of a base class. For $G=1+z$ of depth $n=16+j<24$ use the Hensel points $P_\pm$ of P §2 with $e=2j+3$. The ground-field term of the product has depth at least $8+j\ge9$. Its relative perturbations involving $\alpha-1$ have $D$-valuation at least
$$
       19+3(8+j)+3\min(2j,8),\qquad 38+3(8+j),
$$
respectively. Both exceed $R_D(8)=34$. The factors $X_\pm$ have still deeper classes by $[X_\pm]=-\gamma$ in the product calculation, where here the input of that calculation is $[G]$. At $n=24$ the unramified formula of C27 starts at the restriction of grade sixteen. It follows that every middle product comes from a base class of depth $>8$, a space with only one missing direction modulo $L$.

The direction is attained: take $n=22$, $j=6$. Then the ground-field term starts at $8+j=14$ with leading term $2z/\pi$. Both other contributions lie above $R_D(14)=52$. The two possible nonzero residues of $z$ give both nonzero values in the quotient. A vanishing value is sufficient for a second projection by C27's displacement argument, valid modulo the sum of the two scalar spaces: correct by $\lambda$-multiples on each side and then change one first division by a kernel point to remove any remaining multiple of $c$. Thus the second projection has dimension five and $\dim P=18-5=13$. By U, $P$ contains $U_9$ and $w$, hence $U_8$. The one remaining direction has depth two, since the second projection lies in $U_{17}$ and its unique missing direction has grade twenty-two. More explicitly the graded unit pairs at complementary grades are perfect by local Tate duality and the unit-pairing bound in U. The middle product vanishes on $U_{23}$ and is nonzero on the grade twenty-two class. Therefore the extra annihilator direction is of grade two.


## 3. The alternating form and the fixed class

For $A=\operatorname{Res}^1_{F(\sqrt[3]C)/F}J'$, C07 §4.1 identifies the kernel of the local alternating form on $P$ with **exactly** $L$. By §2 the quotient $P/L$ is a nondegenerate alternating plane. The class $w$ has residual grade fourteen there and any class $\eta$ of grade two in $P$ gives an independent vector. Hence $b_F(w,\eta)\ne0$.

One can adjust $\eta$ by $L$ without changing this value. First annihilate $[4]$ using the grade-eight generator, since $[4]$ has depth sixteen. Next annihilate $w$ using grade sixteen, then $U$ using the unramified grade twenty-four, which pairs with the nonzero valuation of $U$. The later changes leave the earlier tests fixed by the depth bound. This also annihilates $u$. The assertions use only the ordinary and sign classes identified on this split local field. In particular $\eta$ stays of depth two.

## 4. The local lower comparison

Let $X_0=W(M_0)$ and let $\operatorname{pr}_1 W_B$ denote the **full** first projection of the local opposite branch condition, identified over $F$ with the ordinary one. The obstruction to the local lower equation at $\gamma=0$ is tested on
$$
                    \mathcal H=X_0\cap\{d:(0,d)\in W_B\}.
$$
Indeed the admissible changes in the two relevant lower entries are $X_0$ and $\operatorname{pr}_1 W_B$, whose sum has exactly this annihilator by cross duality. Every nonzero class of $\mathcal H$ has depth twenty-three. The second projection is in $U_{17}$ by §2, and $M_0$ has nonzero valuation $8\bmod3$. Thus the only candidates from the omitted axis have grades $17,20,23$ by O. For $17$ and $20$, apply the last paragraph and preceding calculation of V with $k=3$, $j=1,4$ respectively. The exclusion for $j+k<m$ used only the second scalar depth and a first coordinate of depth $\ge m$ in (S1). It therefore applies also to a first coordinate of zero. This proves the assertion about $\mathcal H$.

It is enough to exhibit one actual local branch lift whose first lower entry $p$ has restriction to $D$ of depth $>13$. In fact the prescribed paired lower sum $k_*$ has this property for every choice of paired offsets. On $D$ both paired scalar classes vanish. Put
$$
 q=\alpha\rho/(\rho-1),\qquad q'=\alpha\rho'/(\rho'-1),\qquad
                    A(q)=\frac{q-\zeta}{\zeta q-1}.
$$
These are the first-division choices with $q^3=-H$, $(q')^3=-H'$. The sum is represented by $A(q)/A(q')$ before arbitrary kernel offsets, by the first inverse in C27 and negation of the second point. In the valuation extended from $F$, $q-1$ and $q'-1$ have valuation five, while $q-q'$ has valuation seven. These valuations are unchanged if each of $q,q'$ is multiplied by an arbitrary cube root of unity. The exact difference of the two fractional linear functions therefore gives valuation $8+7-10=5$ before the factor of three, hence at least fifteen in $D$. A different permissible choice of the final coordinates does not enter this formula.

Here is the branch lift. Use the CM description of C07 §2 with $\gamma=0$. After negating one of the two scalar points as required by that convention, one needs two points of common scalar value $y$ whose **sum of middle displacements** equals $w$ up to the prescribed common sign. The first lower entry $p$ is their difference of bottom displacements. Indeed the two literal displacements then have the form $(\eta S-aR_0+p_+T,-\eta S+bR_0+p_-T)$ of that section. Their middle difference determines $a+b$ and their bottom sum gives $p_++p_-$. Over $D$ the resulting $p$ is a character since $c=0$ there. Its restriction to a field killing $y$ is computed by the first inverses and the tangents of any corrections, just as in (S1). Reversing the common sign throughout is harmless.

Start with $y=[1+z]$ of grade twenty-two, using the Hensel points of §2. To the two points add $\lambda$ times the two scalar points $H_\sigma$ near $\zeta^2$, with a common sign chosen so $H_+H_-$ matches the required leading $\zeta^\epsilon$. The residual class of $w$ after this change has grade fourteen. Choose the leading residue of $z$ to match it, as in §2. After restriction to $D$ the remaining middle correction is the restriction of a class in $U_{16}$. It can be supplied by $\lambda$ times scalar points with classes of depth at least thirteen: the matched difference at $l=1$ supplies grade sixteen, and the Hensel points supply $U_{17}$. Any final difference over $F$ itself is a multiple of $c$ and may be adjusted by the kernel offsets as in C27. This gives the exact middle displacement over $F$.

We check the first lower entry. Set $N=D(g)$, $g^3=1+z$. The restriction of $y$ to $D$ has depth $70$, so $D$-grade thirteen restricts to $N$-grade $144+39-140=43$.
* For the two initial Hensel points use the formula of S §2. Here $j=6$ and $e=15$. In the ratio of $f_R(Q_\pm)$ the individual numerator perturbations have $N$-valuation $54$, and the denominator ratio differs from one to $N$-valuation at least $135$. Thus their contribution is above grade $43$. Kernel offsets change this by the class of $\zeta$ only, which has $D$-grade $34$ and so contributes above the same threshold.
* For the two $H_\sigma$ points use $Z=\alpha^\sigma$ and $X=1+H_\sigma$. The numerator of $X f_R$ is $-\pi\alpha^\sigma+\zeta^2\Delta_\sigma$, since $1+\zeta^2(1+\zeta^2)=0$. In their ratio the factors $-\pi$ cancel. The ground-field part differs from one to base depth at least three since $v_F(\Delta_\sigma)=11$. The remaining $\alpha-1$ perturbations have $D$-valuation at least nineteen. The denominator classes have base depth eight. All these terms therefore give $D$-depth strictly above thirteen.
* For the grade-thirteen corrections, (T2) gives $D$-depth $R_D(5)=25$. The higher Hensel points have $D$-depth $>13$ for their tangents by P §2: the ground-field factors start at depth $8+j\ge9$ and the perturbations involving $\alpha-1$ are deeper. At the unramified grade one can take the points near the origin with $Z=\pi\alpha^\sigma$ of C27 §4. Changing a division by the kernel point contributes $[\zeta]$ as above.

It follows that $p$ restricts to $D$ at depth strictly above thirteen, since the only kernel of the last restriction has depth seventy. Hence $p+k_*+wc$ is a base character with restriction above thirteen, the cochain product $wc$ disappearing on $D$. It has base depth at least two by (P3) and the nonunit restriction calculation in U. Its cup with every test in $\mathcal H$ vanishes since $2+23>24$. This proves local compatibility with actual paired points, using the full allowable lower corrections. In particular no separate conjugate-root convention is needed to force the local equation.
