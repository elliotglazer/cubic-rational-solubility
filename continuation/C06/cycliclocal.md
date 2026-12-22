# C06 AI. The local sign spaces over the cyclic cubic

Use the first table of [AH](twostage.md) without the single-row variant at its end. Let $f\ge5$ be odd and prime to three. This note treats the auxiliary scalar label $M$ over $k$ and over $L=L_w$, for $w$ ramified above three, with $\sigma$ a generator of the cubic and $y=\sigma-1$. Write $X_F$ for the sign scalar condition on $M$ over a local field $F$. At a place of $k$ put
$$
 A_F=\{a\in H^1(F,\mu_3):\operatorname{res}(a)\in yX_{L\otimes F}\}.
$$
Use the sum over the three components if $L$ splits. Let $J_i$ denote a Jordan block of length $i$ in characteristic three, and $U_j(F)$ the image of $1+\mathfrak p_F^j$ in $F^\times/F^{\times3}$.

The answers at three, with $F_0=\mathbf Q_3(\pi),\ \pi^3=3$, are

| $F$ | $M$ | multiplicity | $\dim X_F$ | $X_{LF}$ | blocks | $A_F$ |
|---|---|---:|---:|---|---|---|
| $\mathbf Q_3$ | valuation one | $f-1$ | 2 | $U_2$ | $J_1^2$ | 0 |
| $\mathbf Q_3$ | valuation two | $1$ | 1 | $U_1$ | $J_2+J_1$ | $\ker w$ |
| $F_0$ | $\pm[4]\ne u$ | $f$ | 1 | $U_7$ | $J_3+J_2$ | $U_2(F_0)$ |

Here valuation is modulo three. The base column follows from [C07/result.md §4.1](../C07/result.md) and [C08/mwlocal.md](../C08/mwlocal.md). The other columns are proved below. The first two row counts, including the unique row of valuation two, matter for the indices.

## 1. Elementary coordinates

The totally ramified cyclic cubic at the rational place has a uniformizer $\rho$ with
$$
            \rho^3=3(a-\rho^2),\qquad a\in\{1,4,7\}.
$$
Indeed the Eisenstein discriminant is $81a(4-3a)$, a square, and $N\rho=3a$. The three norm lines are distinct since the corresponding ramified characters are nonzero on $4$ and annihilate $3a$. These exhaust the three ramified cubic lines. In its own normalization $v(\sigma\rho-\rho)=2$ by the different, also directly from the derivative.

Over a totally ramified extension of odd degree $e$ here, the unit grades in cube classes are exactly the integers prime to three strictly between $0$ and $3e/2$, one dimension each. This follows by expanding $(1+t)^3$ on both sides of $v(t)=e/2$, using Hensel or successive approximation on the high side. In particular the full sign cohomology includes one additional valuation dimension. The sign scalar condition contains the torsion class $M$ and is represented, outside the distinguished points, by the classes of $H$ with
$$
                   [H(1+H)]=M .
$$
This is the scalar descent function on $Y^2=X^3+16D^2$ for a representative $D$ of $M$, by $H=(Y-4D)/(8D)$ and the torsion class. The signs of $D$ and of $H$ are immaterial to the classes. Inversion and $H\mapsto-1-H$ reduce all nonunit cases to small $H$, retaining the torsion class and the unit $1+H$. For $H,1+H$ units the residue field is $\mathbf F_3$, so $H=(-1+x)/2$ with $v(x)>0$ and $[1-x^2]=[4D]$.

## 2. Rational base

Write $M=[3^s4^j]$, $s=1,2$. Over the cyclic cubic it has a unit representative $D=4^j(a-\rho^2)^{-s}\equiv1+s\rho^2\bmod\rho^3$. The restricted rational unit $[4]$ has depth four, since
$$
          4-(1+\rho)^3=3(1-a)-3\rho .
$$
Thus the restricted rational plane is exactly $U_2$. For small $H$ its valuation is a positive multiple of three, so $1+H$ has grade at least four as a class. A nonzero grade four occurs by solving $H(1+H)=D\rho^3$ at the small root and comparing $1+H$ to $(1+\rho)^3$. The difference starts with $-3\rho$.

For unit $H,1+H$ the grade-two requirement on $[1-x^2]$ forces $s=2$ and $v(x)=1$. If $s=2$, $1-4D$ has valuation two with square leading unit. The square root gives a scalar value of grade one. This proves the asserted $X_{LF}$ in both rows. In particular $y$ vanishes if $s=1$. If $s=2$, $y$ takes a grade-one value to grade two, and annihilates $U_2$. Its image is a line. If $b\in\mathbf Q_3^\times$ represents a preimage in $A_F$, then $\sigma z/z=b t^3$ for local $z,t$. Taking norms gives $b=(Nt)^{-1}$ since the base contains no nontrivial cube roots of unity. Hence $w(b)=0$, giving the claimed line by dimension.

## 3. Pure cubic base

Let $N=F_0(\rho)$. Put $v=\rho/\pi-1$ and $\omega=-\pi/v$. Since
$$
 v^3+3v+3v^2=a-1-\pi^2(1+v)^2,
$$
the valuation of $v$ in units of $\pi$ is $2/3$. Thus $N$ is totally ramified of degree nine and $\omega$ is a uniformizer. In $N$ put
$$
     R=\pi/\omega^3=(1+v)^2+\pi(v+v^2)-(a-1)/\pi^2
             =1-2\omega^2+O(\omega^3).
$$
In particular $3/\omega^9=R^3$ has residue one. The class of $4$ has representative
$$
       \frac{4}{(1+\pi)^3(1-\omega^4)^3}
               =1+\omega^{13}+O(\omega^{14}).
$$
Indeed $4/(1+\pi)^3=1-\pi^4+O(\omega^{15})$, and $\pi^4=\omega^{12}+O(\omega^{14})$. The class of $1+\pi^2$ restricts to grade eight by comparison with $(1+\omega^2)^3$. These are two independent restricted classes.

Take $D$ a representative of $M$ equal to $1+O(\omega^{13})$. In the small-root case $H$ has positive valuation divisible by three and $H(1+H)$ is a cube modulo $\omega^7$. The same is true of $1+H$ since the ring modulo $\omega^7$ has characteristic three and the small root is obtained by iteration. Hence $[1+H]$ has depth at least seven. In the unit case $1-x^2$ is a cube modulo $\omega^{13}$. If $v_N(x)<7$ this forces $v_N(x)=3$ or $6$. More explicitly write
$$
 x^2=-(z^3+3z+3z^2)+O(\omega^{13}),\qquad
                    v_N(z)=2v_N(x)/3 .
$$
For $v_N(x)=3$ the relative error in replacing the right side by $-z^3$ has valuation at least five. For $v_N(x)=6$ it has valuation at least one. In either case $-z$ is a square by the leading residue and even valuation. Taking a suitable square root shows $x$ congruent to a cube modulo $\omega^7$. Thus $H$ is a cube modulo $\omega^7$. This proves $X_N\subseteq U_7$.

If $M=-[4]$, every $x$ of depth at least seven yields $[1-x^2]=0=[4D]$. Differences from $x=0$ give the full $U_7$. If $M=[4]$, let $B=1-\omega^{13}+O(\omega^{14})$ represent $[4D]=[16]$. Then choose
$$
         x^2=1-B(1-\omega^4)^3
                =\omega^{12}-\omega^{13}+O(\omega^{14}),
$$
with $x=\omega^6+\omega^7+O(\omega^8)$. The class of $1-x$ has grade seven by comparison to $(1-\omega^2)^3$. Hence the corresponding $H$ has grade seven too. Replacing this $x$ by any element of $x+\mathfrak p_N^8$ preserves $[1-x^2]$ since changes are of grade at least fourteen and are cubes on the unit ratio. Ratios of the resulting $H$ give the full $U_8$. This proves $X_N=U_7$ for either sign. The five nonzero grades are $7,8,10,11,13$.

The action satisfies $v_N(\sigma\omega-\omega)=2$ since $v_N(\sigma\rho-\rho)=6$. Thus on grades seven and ten, $y$ gives respectively grades eight and eleven. Also $y^2$ is the norm followed by restriction, nonzero on $U_7$. One direct verification uses $U_{10}$ and the trace. The different of $N/F_0$ has exponent four since the two nontrivial conjugates of $\omega$ differ from it in valuation two. Hence
$$
   \operatorname{Tr}_{N/F_0}\mathfrak p_N^{10}
        =\mathfrak p_{F_0}^{\lfloor(10+4)/3\rfloor}
        =\mathfrak p_{F_0}^4.
$$
This identity follows by testing containment in each ideal using the inverse different. The quadratic and cubic terms of $N(1+t)$ are deeper than grade four over $F_0$ for $v_N(t)\ge10$. Grade four restricts nontrivially as shown above. Consequently $yX_N$ contains three independent classes of grades eight, eleven and thirteen, while the two independent restricted classes are fixed. This gives exactly $J_3+J_2$. The fixed space is entirely in $yX_N$ and equals the restriction of $U_2(F_0)$. Restriction of sign classes is injective because $\mu_3(N)=0$ and $N/F_0$ is cyclic. This gives $A_{F_0}$.


## 4. Other places and the indices

All the non-three places at which $w$ is ramified are split for the quadratic character $\chi$ of $K/k$, as in AH. At any place away from three split for $\chi$, the sign space over a local cubic field has dimension one, whether $M$ is ramified or unramified. The order-three action on a line is trivial. Thus if $w_v\ne0$ then $A_F$ is the kernel of restriction, precisely the line of $w_v$ on identifying $\mathbf F_3$ with $\mu_3$. If $w_v=0$ the three copies are cyclically permuted and their diagonal belongs to the image of $y$. This gives $A_F=X_F$. In either case the local index contribution is zero. At a nonsplit non-three place with $w_v\ne0$ the extension is unramified cubic, the local sign space over it has dimension at most one and restriction is injective. Thus $A_F=0$ there. At a nonsplit place with $w_v=0$ one again has $A_F=X_F$. In particular $w$ is in the ordinary dual condition to $A$ at every place. At three this also follows from the norm argument of §2, which applies verbatim to §3.

Use the sole old inert ramified $M$ site with $w=0$ from AH, and one terminal inert $M$ site $q$. There is no other inert $M$ ramification. At a split site all three indices vanish locally. At the old inert site the indices of $M$ over $k$, $M$ over $L$ and $A$ over $k$ receive $1,3,1$. At $q$ they receive respectively $1,1,0$ if $w(q)\ne0$ and $1,3,1$ if $w(q)=0$. With the convention $I=\dim X-\dim Y$ this gives
$$
\begin{aligned}
 I_{M,k}&=-1-2f+2(f-1)+1+f+1+1=f,\\
 I_{M,L}&=-1-6f+2(f-1)+3+5f+3+1+2{\bf1}_{w(q)=0}
                =f+4+2{\bf1}_{w(q)=0},\\
 I_{A,\mathrm{pre}}&=-1-2f+1+2f+1=1,\qquad
 I_{A,\mathrm{final}}=1+{\bf1}_{w(q)=0}.
\end{aligned}
$$
The preterminal $A$ index uses unramified conditions at the eventual terminal site. The $k$ and $L$ constant terms are both $-1$ since neither field contains the cube roots of unity. The archimedean terms use total imaginary degrees $4f$ and $12f$. In particular both possible terminal values preserve the claimed lower bound for $I_{M,L}$.

The calculation provides local data and indices for the argument under development in C27. The global rank bounds, descent of invariant classes and Cassels–Tate comparison require separate proofs.
